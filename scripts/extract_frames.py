#!/usr/bin/env python3
"""
Automated FFmpeg/FFprobe frame & contact-sheet extractor for Anatolia Video Factory.
For every video in raw/<account>/, extracts:
  - duration, resolution, aspect ratio, fps, audio presence
  - a clean 3x3 timestamped contact sheet (9 frames across 6%..94% of duration)
Saves contact sheets to contact_sheets/<account>/<id>.jpg and writes inventory.json.
"""

import concurrent.futures
import json
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE_DIR = Path(r"c:\Users\alios\Downloads\anatolia_video_factory")
RAW_DIR = BASE_DIR / "raw"
SHEETS_DIR = BASE_DIR / "contact_sheets"
INVENTORY_PATH = BASE_DIR / "inventory.json"

PEOPLE_ALLOWED_MAP = {
    "fb_anatoliabolivia": True,
    "fb_AnatoliaconceptSC": True,
    "fb_anatoliaconcept_lp": True,
    "ig_anatoliaconcept_cbba": True,
    "ig_anatolia_santacruz": True,
    "ig_anatoliaconcept_lapaz": True,
    "ig_casalfombras": False,
    "ig_alfombras_turcas": False,
    "ig_mundo_de_alfombras": False,
    "tt_anatoliaconcept_s": True,
    "tt_anatolia_concept_cbba": True,
    "tt_anatoliaconcept": False,
}


def probe_video(path: Path) -> dict:
    cmd = [
        "ffprobe", "-v", "quiet",
        "-print_format", "json",
        "-show_format", "-show_streams",
        str(path),
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if proc.returncode != 0:
        return {}
    data = json.loads(proc.stdout)
    vstream = next((s for s in data.get("streams", []) if s.get("codec_type") == "video"), {})
    astream = next((s for s in data.get("streams", []) if s.get("codec_type") == "audio"), None)
    dur = float(data.get("format", {}).get("duration") or vstream.get("duration") or 0)
    w = int(vstream.get("width") or 0)
    h = int(vstream.get("height") or 0)
    fps_str = vstream.get("r_frame_rate", "0/1")
    try:
        num, den = fps_str.split("/")
        fps = round(float(num) / float(den), 2) if float(den) else 0
    except Exception:
        fps = 0
    return {
        "duration": round(dur, 2),
        "width": w,
        "height": h,
        "orientation": "vertical" if h > w else ("square" if h == w else "horizontal"),
        "fps": fps,
        "has_audio": astream is not None,
        "size_mb": round(path.stat().st_size / 1e6, 2),
    }


def make_contact_sheet(video_path: Path, out_jpg: Path, duration: float, label: str) -> list[float]:
    out_jpg.parent.mkdir(parents=True, exist_ok=True)
    if duration <= 0.5:
        timestamps = [0.0]
    else:
        # 9 evenly spaced timestamps from 5% to 95%
        timestamps = [round(duration * (0.05 + 0.90 * i / 8.0), 2) for i in range(9)]

    tmp_dir = out_jpg.parent / f".tmp_{video_path.stem}"
    tmp_dir.mkdir(exist_ok=True)
    frames = []
    try:
        for idx, ts in enumerate(timestamps):
            fp = tmp_dir / f"f{idx}.jpg"
            cmd = [
                "ffmpeg", "-y", "-loglevel", "error",
                "-ss", str(ts),
                "-i", str(video_path),
                "-frames:v", "1",
                "-vf", "scale=320:-2",
                "-q:v", "4",
                str(fp),
            ]
            subprocess.run(cmd, capture_output=True, timeout=20)
            if fp.exists():
                frames.append((ts, Image.open(fp).convert("RGB")))

        if not frames:
            return []

        fw, fh = frames[0][1].size
        cols = 3
        rows = (len(frames) + cols - 1) // cols
        header_h = 34
        pad = 6
        sheet_w = cols * fw + (cols + 1) * pad
        sheet_h = header_h + rows * fh + (rows + 1) * pad
        sheet = Image.new("RGB", (sheet_w, sheet_h), (18, 18, 22))
        draw = ImageDraw.Draw(sheet)

        try:
            font = ImageFont.truetype("arial.ttf", 16)
            font_sm = ImageFont.truetype("arial.ttf", 14)
        except Exception:
            font = ImageFont.load_default()
            font_sm = font

        draw.text((10, 8), f"{label} | {duration:.1f}s", fill=(245, 245, 245), font=font)

        for i, (ts, img) in enumerate(frames):
            r = i // cols
            c = i % cols
            x = pad + c * (fw + pad)
            y = header_h + pad + r * (fh + pad)
            if img.size != (fw, fh):
                img = img.resize((fw, fh))
            sheet.paste(img, (x, y))
            # Timestamp badge
            badge = f"#{i+1} {ts:.1f}s"
            draw.rectangle([x + 4, y + 4, x + 98, y + 26], fill=(0, 0, 0))
            draw.text((x + 8, y + 7), badge, fill=(255, 220, 80), font=font_sm)

        sheet.save(out_jpg, "JPEG", quality=82)
        return timestamps
    finally:
        for _, im in frames:
            try:
                im.close()
            except Exception:
                pass
        for p in tmp_dir.glob("*"):
            try:
                p.unlink()
            except Exception:
                pass
        try:
            tmp_dir.rmdir()
        except Exception:
            pass


def compute_dhash(img_path: Path, hash_size: int = 8) -> str:
    try:
        with Image.open(img_path) as im:
            # Crop out header text so same video with different account header hashes identically
            w, h = im.size
            body = im.crop((0, 36, w, h)).convert("L").resize((hash_size + 1, hash_size), Image.Resampling.LANCZOS)
            pixels = list(body.getdata())
            bits = []
            for row in range(hash_size):
                row_start = row * (hash_size + 1)
                for col in range(hash_size):
                    bits.append("1" if pixels[row_start + col] > pixels[row_start + col + 1] else "0")
            return f"{int(''.join(bits), 2):016x}"
    except Exception:
        return ""


def process_one(video_path: Path) -> dict | None:
    acc = video_path.parent.name
    vid_id = video_path.stem
    sheet_path = SHEETS_DIR / acc / f"{vid_id}.jpg"
    meta = probe_video(video_path)
    if not meta or meta.get("duration", 0) <= 0:
        return None

    # Read yt-dlp info.json if present for caption/title/uploader
    caption = ""
    title = ""
    info_path = video_path.with_suffix(".info.json")
    if info_path.exists():
        try:
            info = json.loads(info_path.read_text(encoding="utf-8"))
            caption = (info.get("description") or "")[:500]
            title = (info.get("title") or "")[:200]
        except Exception:
            pass

    if not sheet_path.exists():
        people_tag = "PEOPLE_OK" if PEOPLE_ALLOWED_MAP.get(acc, False) else "NO_PEOPLE"
        timestamps = make_contact_sheet(video_path, sheet_path, meta["duration"], f"{acc}/{vid_id} [{people_tag}]")
    else:
        dur = meta["duration"]
        timestamps = [round(dur * (0.05 + 0.90 * i / 8.0), 2) for i in range(9)]

    dhash = compute_dhash(sheet_path) if sheet_path.exists() else ""

    return {
        "key": f"{acc}/{vid_id}",
        "account": acc,
        "id": vid_id,
        "people_allowed": PEOPLE_ALLOWED_MAP.get(acc, False),
        "video_path": str(video_path),
        "sheet_path": str(sheet_path),
        "dhash": dhash,
        "timestamps": timestamps,
        "title": title,
        "caption": caption,
        **meta,
    }


def hamming(h1: str, h2: str) -> int:
    if not h1 or not h2 or len(h1) != len(h2):
        return 64
    return (int(h1, 16) ^ int(h2, 16)).bit_count()


def main():
    videos = sorted(
        p for p in RAW_DIR.glob("*/*.mp4")
        if ".fdash-" not in p.name and ".f" not in p.stem and p.stat().st_size > 20_000
    )
    print(f"=== EXTRACTING FRAMES FOR {len(videos)} VIDEOS ===", flush=True)
    items = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        futs = [ex.submit(process_one, v) for v in videos]
        for i, fut in enumerate(concurrent.futures.as_completed(futs), 1):
            res = fut.result()
            if res:
                items.append(res)
            if i % 25 == 0 or i == len(videos):
                print(f"  Processed {i}/{len(videos)} videos...", flush=True)

    # Prefer keeping primary requested accounts first when marking duplicates
    priority = {
        "fb_anatoliabolivia": 0,
        "fb_AnatoliaconceptSC": 1,
        "fb_anatoliaconcept_lp": 2,
        "ig_casalfombras": 3,
        "ig_alfombras_turcas": 4,
        "ig_mundo_de_alfombras": 5,
        "ig_anatoliaconcept_cbba": 6,
        "ig_anatolia_santacruz": 7,
        "ig_anatoliaconcept_lapaz": 8,
    }
    items.sort(key=lambda x: (priority.get(x["account"], 99), x["id"]))

    seen_hashes: list[tuple[str, str]] = []
    dup_count = 0
    for it in items:
        h = it.get("dhash", "")
        dup_of = None
        if h:
            for prev_key, prev_h in seen_hashes:
                if hamming(h, prev_h) <= 5:
                    dup_of = prev_key
                    break
        it["duplicate_of"] = dup_of
        if dup_of:
            dup_count += 1
        elif h:
            seen_hashes.append((it["key"], h))

    INVENTORY_PATH.write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")
    unique_count = len(items) - dup_count
    print(f"=== SAVED INVENTORY: {len(items)} total ({unique_count} unique, {dup_count} near-duplicates) -> {INVENTORY_PATH} ===", flush=True)


if __name__ == "__main__":
    main()
