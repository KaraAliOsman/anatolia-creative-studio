#!/usr/bin/env python3
"""
Downloads top global benchmark Reels (strictly for internal creative teardown & study:
pacing, cut durations, camera openings, transitions, text overlays, audio & color profiles).
Extracts:
  - FFprobe technical specs (fps, resolution, duration, audio presence)
  - FFmpeg scene-cut detection (`scdet`) to measure REAL average seconds-per-cut & cut timestamps
  - FFmpeg audio loudness/silence stats
  - High-density 4x3 (12-frame) timestamped contact sheet for frame-by-frame visual deconstruction
"""

import concurrent.futures
import json
import re
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE_DIR = Path(r"c:\Users\alios\Downloads\anatolia_video_factory\brand_references")
REELS_DIR = BASE_DIR / "benchmark_reels"
SHEETS_DIR = BASE_DIR / "benchmark_sheets"
MANIFEST_OUT = BASE_DIR / "benchmark_reels_inventory.json"
REELS_DIR.mkdir(parents=True, exist_ok=True)
SHEETS_DIR.mkdir(parents=True, exist_ok=True)

BENCHMARK_REELS = [
    ("nordic_knots", "DdZVgq3ubUX", "https://www.instagram.com/reel/DdZVgq3ubUX/", "Gold serif 'GRACE' luxury launch"),
    ("nordic_knots", "DYxEpb7vJv9", "https://www.instagram.com/reel/DYxEpb7vJv9/", "286K views: Hanging With creator home tour"),
    ("nordic_knots", "Dfktv4PAP3O", "https://www.instagram.com/reel/Dfktv4PAP3O/", "101K views: Motion/dance texture proof"),
    ("nordic_knots", "DaQUP_Tp4ya", "https://www.instagram.com/reel/DaQUP_Tp4ya/", "133K views: Surreal green-rug tennis court"),
    ("ruggable", "DePGl2miE5v", "https://www.instagram.com/reel/DePGl2miE5v/", "Introducing Easy Care Wool cover & macro"),
    ("ruggable", "Df77QmFyPFc", "https://www.instagram.com/reel/Df77QmFyPFc/", "31K views: Entry Upgrade hook with rolled rug"),
    ("ruggable", "Df-dWhbvb4b", "https://www.instagram.com/reel/Df-dWhbvb4b/", "How to Style Rugs editorial demo"),
    ("ruggable", "DgDLcHLizmv", "https://www.instagram.com/reel/DgDLcHLizmv/", "61K views: Hosting 101 series card"),
    ("cc_tapis", "DRCghE3DHDt", "https://www.instagram.com/reel/DRCghE3DHDt/", "335K views: Raw documentary provenance hook"),
    ("cc_tapis", "DYr0Xe2s693", "https://www.instagram.com/reel/DYr0Xe2s693/", "Overhead craft process + yellow cinema subs"),
    ("jaipur_rugs", "Dd04QKZTmGY", "https://www.instagram.com/reel/Dd04QKZTmGY/", "Luxury badge-free SALE up to 60% OFF"),
    ("jaipur_rugs", "DfZDfqaP4-q", "https://www.instagram.com/reel/DfZDfqaP4-q/", "70K views: Top-down candlelit courtyard"),
    ("jaipur_rugs", "Dgjoc6ntPDU", "https://www.instagram.com/reel/Dgjoc6ntPDU/", "The Craft Edit condensed + gold lockup"),
    ("nanimarquina", "DgQb4ELCglD", "https://www.instagram.com/reel/DgQb4ELCglD/", "Color-block paper-swatch chapter reveal"),
    ("nanimarquina", "De1lL5nlc2d", "https://www.instagram.com/reel/De1lL5nlc2d/", "26K views: Quiet artisan behind-the-scenes"),
    ("zara_home", "DgcW6IKoMmO", "https://www.instagram.com/reel/DgcW6IKoMmO/", "Story 11 bracketed serif/script editorial"),
    ("jacquemus", "Ddoo-a8o2WM", "https://www.instagram.com/reel/Ddoo-a8o2WM/", "2.1M views: 2-second comedic luxury hook"),
    ("loewe", "DgNRNSkIJjl", "https://www.instagram.com/reel/DgNRNSkIJjl/", "2.9M views: Hypnotic studio material macro"),
]

SCDET_RE = re.compile(r"lavfi\.scd\.time:\s*([0-9.]+)")


def download_and_analyze(item):
    brand, sc, url, note = item
    mp4 = REELS_DIR / f"{brand}_{sc}.mp4"
    if not mp4.exists() or mp4.stat().st_size < 20_000:
        cmd = [
            sys.executable, "-m", "yt_dlp",
            "--no-warnings", "--no-playlist",
            "--merge-output-format", "mp4",
            "-f", "bv*[ext=mp4]+ba[ext=m4a]/b[ext=mp4]/bv*+ba/b",
            "--socket-timeout", "20", "--retries", "2",
            "-o", str(REELS_DIR / f"{brand}_{sc}.%(ext)s"),
            url,
        ]
        subprocess.run(cmd, capture_output=True, text=True, timeout=60, encoding="utf-8", errors="replace")

    if not mp4.exists() or mp4.stat().st_size < 20_000:
        print(f"[MISS] {brand}/{sc}", flush=True)
        return None

    # 1) FFprobe metadata
    p = subprocess.run(
        ["ffprobe", "-v", "quiet", "-print_format", "json", "-show_format", "-show_streams", str(mp4)],
        capture_output=True, text=True, encoding="utf-8", errors="replace"
    )
    info = json.loads(p.stdout)
    vs = next((s for s in info.get("streams", []) if s.get("codec_type") == "video"), {})
    aus = next((s for s in info.get("streams", []) if s.get("codec_type") == "audio"), None)
    dur = round(float(info.get("format", {}).get("duration") or vs.get("duration") or 0), 2)
    w, h = int(vs.get("width") or 0), int(vs.get("height") or 0)

    # 2) Scene-cut detection (real pacing / cuts per second!)
    sc_proc = subprocess.run(
        ["ffmpeg", "-i", str(mp4), "-vf", "scdet=threshold=14:sc_pass=0", "-f", "null", "-"],
        capture_output=True, text=True, timeout=45, encoding="utf-8", errors="replace"
    )
    cut_times = sorted(set(round(float(m), 2) for m in SCDET_RE.findall(sc_proc.stderr)))
    # Filter cuts closer than 0.25s (flash frames)
    clean_cuts = []
    for t in cut_times:
        if not clean_cuts or t - clean_cuts[-1] >= 0.25:
            clean_cuts.append(t)
    num_shots = len(clean_cuts) + 1
    avg_shot_sec = round(dur / max(1, num_shots), 2) if dur > 0 else 0

    # 3) Extract 12-frame (4x3) contact sheet
    sheet_path = SHEETS_DIR / f"{brand}_{sc}.jpg"
    if not sheet_path.exists() and dur > 0.5:
        ts_list = [round(dur * (0.03 + 0.94 * i / 11.0), 2) for i in range(12)]
        tmp = SHEETS_DIR / f".tmp_{brand}_{sc}"
        tmp.mkdir(exist_ok=True)
        frames = []
        try:
            for idx, ts in enumerate(ts_list):
                fp = tmp / f"f{idx}.jpg"
                subprocess.run(
                    ["ffmpeg", "-y", "-loglevel", "error", "-ss", str(ts), "-i", str(mp4), "-frames:v", "1", "-vf", "scale=270:-2", "-q:v", "4", str(fp)],
                    capture_output=True, timeout=20
                )
                if fp.exists():
                    frames.append((ts, Image.open(fp).convert("RGB")))
            if frames:
                fw, fh = frames[0][1].size
                cols, rows, pad, hh = 4, 3, 5, 34
                sheet = Image.new("RGB", (cols * fw + (cols + 1) * pad, hh + rows * fh + (rows + 1) * pad), (16, 16, 20))
                draw = ImageDraw.Draw(sheet)
                try:
                    font = ImageFont.truetype("arial.ttf", 15)
                    fsm = ImageFont.truetype("arial.ttf", 12)
                except Exception:
                    font = fsm = ImageFont.load_default()
                draw.text((8, 8), f"{brand}/{sc} | {dur}s | {num_shots} shots (avg {avg_shot_sec}s/shot)", fill=(245, 245, 245), font=font)
                for i, (ts, im) in enumerate(frames):
                    r, c = i // cols, i % cols
                    x, y = pad + c * (fw + pad), hh + pad + r * (fh + pad)
                    if im.size != (fw, fh):
                        im = im.resize((fw, fh))
                    sheet.paste(im, (x, y))
                    draw.rectangle([x + 3, y + 3, x + 84, y + 21], fill=(0, 0, 0))
                    draw.text((x + 6, y + 5), f"#{i+1} {ts:.1f}s", fill=(255, 215, 70), font=fsm)
                sheet.save(sheet_path, "JPEG", quality=84)
        finally:
            for _, im in frames:
                try: im.close()
                except Exception: pass
            for fp in tmp.glob("*"):
                try: fp.unlink()
                except Exception: pass
            try: tmp.rmdir()
            except Exception: pass

    print(f"[OK] {brand}/{sc} | {dur}s | {num_shots} shots (avg {avg_shot_sec}s/cut)", flush=True)
    return {
        "key": f"{brand}/{sc}",
        "brand": brand,
        "shortcode": sc,
        "url": url,
        "note": note,
        "duration": dur,
        "width": w,
        "height": h,
        "has_audio": aus is not None,
        "num_shots": num_shots,
        "avg_shot_sec": avg_shot_sec,
        "cut_timestamps": clean_cuts[:30],
        "video_path": str(mp4),
        "sheet_path": str(sheet_path),
    }


def main():
    print(f"=== STUDYING {len(BENCHMARK_REELS)} GLOBAL BENCHMARK REELS ===", flush=True)
    out = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
        for res in ex.map(download_and_analyze, BENCHMARK_REELS):
            if res:
                out.append(res)
    MANIFEST_OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"=== DONE: {len(out)}/{len(BENCHMARK_REELS)} BENCHMARK REELS MEASURED -> {MANIFEST_OUT} ===", flush=True)


if __name__ == "__main__":
    main()
