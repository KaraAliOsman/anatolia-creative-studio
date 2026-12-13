#!/usr/bin/env python3
"""
Ultra-Fast Hybrid OpenCV + FFmpeg 16-Frame (4x4) Contact Sheet & Deduplication Extractor.
- Reuses existing inventory.json metadata for already-extracted videos in <1s!
- Extracts crisp 4x4 labeled contact sheets (16 frames) for ALL new videos using OpenCV
  with automatic FFmpeg fallback for AV1/HEVC/VP9 codecs that OpenCV struggles to seek.
- Computes perceptual dHash to deduplicate cross-posted reels across FB/IG/TikTok.
"""

import concurrent.futures
import json
import subprocess
import tempfile
from pathlib import Path
import cv2
from PIL import Image, ImageDraw, ImageFont

BASE_DIR = Path(r"c:\Users\alios\Downloads\anatolia_video_factory")
RAW_DIR = BASE_DIR / "raw"
SHEETS_DIR = BASE_DIR / "contact_sheets_16"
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
    "tt_casalfombras": False,
    "tt_alfombras_turcas": False,
    "tt_alfombrasturcas": False,
    "tt_mundo_de_alfombras": False,
    "local_bolivia_03videos": True,
    "local_externa_03videos": False,
    "ig_anatolia_concept_pe": False,
    "fb_casaalfombras": False,
    "fb_casalfombrasoficial": False,
    "fb_alfombras_turcas": False,
    "fb_anatoliaconcept_pe": False,
    "ig_anatoliaconcept_cl": True,
    "fb_anatoliaconcept_cl": True,
}

try:
    FONT_HDR = ImageFont.truetype("arial.ttf", 14)
    FONT_BDG = ImageFont.truetype("arial.ttf", 11)
except Exception:
    FONT_HDR = FONT_BDG = ImageFont.load_default()


def compute_dhash(img: Image.Image, hash_size: int = 8) -> str:
    w, h = img.size
    body = img.crop((0, 30, w, h)).convert("L").resize((hash_size + 1, hash_size), Image.Resampling.LANCZOS)
    pixels = list(body.get_flattened_data()) if hasattr(body, "get_flattened_data") else list(body.getdata())
    bits = []
    for row in range(hash_size):
        rs = row * (hash_size + 1)
        for col in range(hash_size):
            bits.append("1" if pixels[rs + col] > pixels[rs + col + 1] else "0")
    return f"{int(''.join(bits), 2):016x}"


def ffprobe_meta(video_path: Path) -> tuple[float, int, int, float]:
    try:
        r = subprocess.run(
            [
                "ffprobe", "-v", "error", "-select_streams", "v:0",
                "-show_entries", "stream=width,height,r_frame_rate,duration:format=duration",
                "-of", "json", str(video_path),
            ],
            capture_output=True, text=True, timeout=10,
        )
        data = json.loads(r.stdout)
        st = (data.get("streams") or [{}])[0]
        fmt = data.get("format") or {}
        w = int(st.get("width") or 0)
        h = int(st.get("height") or 0)
        dur = float(fmt.get("duration") or st.get("duration") or 0.0)
        fps_str = st.get("r_frame_rate") or "30/1"
        if "/" in fps_str:
            a, b = fps_str.split("/", 1)
            fps = float(a) / max(1.0, float(b))
        else:
            fps = float(fps_str)
        if fps <= 0 or fps > 240:
            fps = 30.0
        return round(dur, 2), w, h, round(fps, 2)
    except Exception:
        return 0.0, 0, 0, 30.0


def extract_frames_ffmpeg(video_path: Path, dur: float, target_w: int, target_h: int) -> list[tuple[float, Image.Image]]:
    """Fast single-pass ffmpeg 16-frame extraction for codecs OpenCV cannot seek quickly."""
    timestamps = [round(dur * (0.04 + 0.92 * i / 15.0), 2) for i in range(16)]
    rate = max(0.05, 16.0 / max(dur, 1.0))
    frames = []
    with tempfile.TemporaryDirectory() as td:
        out_pat = str(Path(td) / "f_%02d.jpg")
        cmd = [
            "ffmpeg", "-y", "-v", "error", "-i", str(video_path),
            "-vf", f"fps={rate:.4f},scale={target_w}:{target_h}:flags=fast_bilinear",
            "-frames:v", "16", "-q:v", "5", out_pat,
        ]
        try:
            subprocess.run(cmd, capture_output=True, timeout=25)
        except Exception:
            return []
        files = sorted(Path(td).glob("f_*.jpg"))
        for i, fp in enumerate(files[:16]):
            try:
                im = Image.open(fp).convert("RGB")
                if im.size != (target_w, target_h):
                    im = im.resize((target_w, target_h), Image.Resampling.BILINEAR)
                ts = timestamps[min(i, len(timestamps) - 1)]
                frames.append((ts, im))
            except Exception:
                pass
    return frames


def save_sheet(frames: list[tuple[float, Image.Image]], sheet_path: Path, acc: str, vid_id: str, dur: float, target_w: int, target_h: int) -> str:
    cols, pad, hh = 4, 4, 28
    rows = (len(frames) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * target_w + (cols + 1) * pad, hh + rows * target_h + (rows + 1) * pad), (15, 16, 20))
    draw = ImageDraw.Draw(sheet)
    ptag = "PEOPLE_OK" if PEOPLE_ALLOWED_MAP.get(acc, False) else "NO_PEOPLE"
    draw.text((8, 6), f"{acc}/{vid_id} [{ptag}] | {dur:.1f}s | 16f (4x4)", fill=(242, 242, 242), font=FONT_HDR)
    for i, (ts, im) in enumerate(frames):
        r, c = i // cols, i % cols
        x, y = pad + c * (target_w + pad), hh + pad + r * (target_h + pad)
        sheet.paste(im, (x, y))
        draw.rectangle([x + 3, y + 3, x + 76, y + 19], fill=(0, 0, 0))
        draw.text((x + 6, y + 4), f"#{i+1} {ts:.1f}s", fill=(255, 215, 70), font=FONT_BDG)
    sheet.save(sheet_path, "JPEG", quality=75, optimize=True)
    return compute_dhash(sheet)


def process_one(video_path: Path) -> dict | None:
    acc = video_path.parent.name
    vid_id = video_path.stem
    sheet_path = SHEETS_DIR / acc / f"{vid_id}.jpg"
    sheet_path.parent.mkdir(parents=True, exist_ok=True)

    # Probe metadata cleanly via ffprobe (handles AV1/VP9/HEVC reliably without OpenCV hangs!)
    dur, w, h, fps = ffprobe_meta(video_path)
    if dur <= 0.4 or w <= 0 or h <= 0:
        # Fallback to OpenCV metadata
        cap = cv2.VideoCapture(str(video_path))
        if cap.isOpened():
            fps = float(cap.get(cv2.CAP_PROP_FPS) or 30.0)
            if fps <= 0 or fps > 240:
                fps = 30.0
            nframes = int(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0)
            w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH) or 0)
            h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT) or 0)
            dur = round(nframes / fps, 2) if nframes > 0 else 0.0
            cap.release()
    if dur <= 0.4 or w <= 0 or h <= 0:
        return None

    timestamps = [round(dur * (0.04 + 0.92 * i / 15.0), 2) for i in range(16)]
    dhash = ""

    if sheet_path.exists() and sheet_path.stat().st_size > 8000:
        try:
            with Image.open(sheet_path) as existing_im:
                dhash = compute_dhash(existing_im)
        except Exception:
            dhash = ""

    if not dhash:
        target_w = 220
        target_h = max(120, int(round(h * (target_w / w))))
        if target_h % 2 == 1:
            target_h += 1
        # Use single-pass ffmpeg (fast, handles H264/HEVC/VP9/AV1 cleanly, never hangs!)
        frames = extract_frames_ffmpeg(video_path, dur, target_w, target_h)
        if not frames:
            return None
        dhash = save_sheet(frames, sheet_path, acc, vid_id, dur, target_w, target_h)

    caption, title = "", ""
    info_path = video_path.with_suffix(".info.json")
    if info_path.exists():
        try:
            info = json.loads(info_path.read_text(encoding="utf-8"))
            caption = (info.get("description") or "")[:420]
            title = (info.get("title") or "")[:180]
        except Exception:
            pass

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
        "duration": dur,
        "width": w,
        "height": h,
        "orientation": "vertical" if h > w else ("square" if h == w else "horizontal"),
        "fps": round(fps, 2),
        "has_audio": True,
        "size_mb": round(video_path.stat().st_size / 1e6, 2),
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

    # Load existing inventory to skip re-probing already-extracted valid entries!
    cached_by_key = {}
    if INVENTORY_PATH.exists():
        try:
            for it in json.loads(INVENTORY_PATH.read_text(encoding="utf-8")):
                sp = Path(it.get("sheet_path") or "")
                if it.get("dhash") and sp.exists() and sp.stat().st_size > 8000:
                    # Always refresh people_allowed from PEOPLE_ALLOWED_MAP
                    it["people_allowed"] = PEOPLE_ALLOWED_MAP.get(it["account"], False)
                    cached_by_key[it["key"]] = it
        except Exception:
            pass

    items = []
    todo = []
    for v in videos:
        key = f"{v.parent.name}/{v.stem}"
        if key in cached_by_key:
            items.append(cached_by_key[key])
        else:
            todo.append(v)

    print(f"=== FAST FFMPEG 16-FRAME EXTRACTION: {len(videos)} total ({len(items)} cached, {len(todo)} NEW to extract) ===", flush=True)

    failed = 0
    if todo:
        with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
            for idx, res in enumerate(ex.map(process_one, todo), 1):
                if res:
                    items.append(res)
                else:
                    failed += 1
                if idx % 50 == 0 or idx == len(todo):
                    print(f"  Extracted {idx}/{len(todo)} new (total_ok={len(items)}, failed={failed})", flush=True)

    priority = {
        "fb_anatoliabolivia": 0, "fb_AnatoliaconceptSC": 1, "fb_anatoliaconcept_lp": 2,
        "tt_anatoliaconcept_s": 3, "tt_anatolia_concept_cbba": 4,
        "local_bolivia_03videos": 5,
        "ig_anatoliaconcept_cbba": 6, "ig_anatolia_santacruz": 7, "ig_anatoliaconcept_lapaz": 8,
        "ig_anatoliaconcept_cl": 9, "fb_anatoliaconcept_cl": 10,
        "ig_casalfombras": 11, "ig_alfombras_turcas": 12, "ig_mundo_de_alfombras": 13,
        "ig_anatolia_concept_pe": 14, "fb_casaalfombras": 15, "fb_alfombras_turcas": 16,
        "fb_anatoliaconcept_pe": 17, "fb_casalfombrasoficial": 18,
        "tt_anatoliaconcept": 19, "tt_casalfombras": 20, "tt_alfombras_turcas": 21,
        "tt_alfombrasturcas": 22, "tt_mundo_de_alfombras": 23, "local_externa_03videos": 24,
    }
    items.sort(key=lambda x: (priority.get(x["account"], 99), x["id"]))

    seen_hashes: list[tuple[str, str]] = []
    dup_count = 0
    for it in items:
        h = it.get("dhash", "")
        dup_of = None
        if h:
            for pk, ph in seen_hashes:
                if hamming(h, ph) <= 5:
                    dup_of = pk
                    break
        it["duplicate_of"] = dup_of
        if dup_of:
            dup_count += 1
        elif h:
            seen_hashes.append((it["key"], h))

    INVENTORY_PATH.write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")
    uniq = len(items) - dup_count
    print(f"=== SAVED 16-FRAME INVENTORY: {len(items)} total ({uniq} unique, {dup_count} duplicates, {failed} failed) ===", flush=True)


if __name__ == "__main__":
    main()
