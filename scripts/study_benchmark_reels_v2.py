#!/usr/bin/env python3
"""
Downloads 30 NEW global benchmark Reels (+ keeps original 18 = 48 TOTAL global Reels!),
measures exact FFmpeg scdet cuts & avg shot duration, and generates crisp 4x4 (16-FRAME!)
contact sheets for ALL 48 benchmark Reels in brand_references/benchmark_sheets_16/.
"""

import concurrent.futures
import json
import re
import subprocess
import sys
from pathlib import Path
import cv2
from PIL import Image, ImageDraw, ImageFont

BASE_DIR = Path(r"c:\Users\alios\Downloads\anatolia_video_factory\brand_references")
REELS_DIR = BASE_DIR / "benchmark_reels"
SHEETS_16 = BASE_DIR / "benchmark_sheets_16"
INV_OUT = BASE_DIR / "benchmark_reels_inventory.json"
REELS_DIR.mkdir(parents=True, exist_ok=True)
SHEETS_16.mkdir(parents=True, exist_ok=True)

ALL_BENCHMARKS = [
    # Original 18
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
    # 30 NEW global benchmark Reels!
    ("coldpicnic", "DZNRY-AubzO", "https://www.instagram.com/reel/DZNRY-AubzO/", "Stop-motion artistic rug craft showcase"),
    ("coldpicnic", "DdY-OUlOGkU", "https://www.instagram.com/reel/DdY-OUlOGkU/", "Stop-motion showcase of 12 zodiac mats"),
    ("coldpicnic", "DLC_ZTQOXir", "https://www.instagram.com/reel/DLC_ZTQOXir/", "Artistic crocodile rug stop-motion reel"),
    ("coldpicnic", "DDe7L4ZRbKI", "https://www.instagram.com/reel/DDe7L4ZRbKI/", "Recycled cotton cream textile showcase"),
    ("coldpicnic", "DeKAKO3uNaj", "https://www.instagram.com/reel/DeKAKO3uNaj/", "Artisan deadstock yarns rug craft"),
    ("studiomcgee", "DgXrUemhG5u", "https://www.instagram.com/reel/DgXrUemhG5u/", "1.2M views: English countryside Christmas styling"),
    ("studiomcgee", "DZaG94RCFRp", "https://www.instagram.com/reel/DZaG94RCFRp/", "713K views: Main-level interior design install reveal"),
    ("studiomcgee", "DgdVf9ANGP3", "https://www.instagram.com/reel/DgdVf9ANGP3/", "655K views: Warm luxury project color showcase"),
    ("studiomcgee", "DgJD3SiPuF7", "https://www.instagram.com/reel/DgJD3SiPuF7/", "452K views: Holiday bow & Christmas interior styling"),
    ("bangolufsen", "DeEyJZIGPSg", "https://www.instagram.com/reel/DeEyJZIGPSg/", "68K views: Gather around sound luxury lifestyle"),
    ("bangolufsen", "DgIERnBin3V", "https://www.instagram.com/reel/DgIERnBin3V/", "48K views: Sculptural holiday centerpiece macro"),
    ("bangolufsen", "DfSDBz3jAT9", "https://www.instagram.com/reel/DfSDBz3jAT9/", "46K views: Dark luxury seasonal transition & sound"),
    ("bangolufsen", "DemOEQAiqoK", "https://www.instagram.com/reel/DemOEQAiqoK/", "38K views: Sculptural home macro product showcase"),
    ("archdigest", "DgkxI_JBECS", "https://www.instagram.com/reel/DgkxI_JBECS/", "Chicago architectural home tour"),
    ("archdigest", "Dgkcq7ds6B2", "https://www.instagram.com/reel/Dgkcq7ds6B2/", "362K likes: Sculptural architectural installation"),
    ("archdigest", "DgiTLYuOMn7", "https://www.instagram.com/reel/DgiTLYuOMn7/", "West Village apartment interior design tour"),
    ("archdigest", "DgfnpdDhQm_", "https://www.instagram.com/reel/DgfnpdDhQm_/", "Iconic Elrod House architectural tour"),
    ("archdigest", "DgdYrZ6J0FZ", "https://www.instagram.com/reel/DgdYrZ6J0FZ/", "AD100 interior design & architecture showcase"),
    ("aesop", "Df1oKJrKoms", "https://www.instagram.com/reel/Df1oKJrKoms/", "164K views: Tactile minimalist luxury voyage"),
    ("aesop", "DfrddZaKV-2", "https://www.instagram.com/reel/DfrddZaKV-2/", "130K views: Sculptural gift collection quiet calm"),
    ("aesop", "DgpmLyNpljz", "https://www.instagram.com/reel/DgpmLyNpljz/", "93K views: Tactile silver edition studio calm"),
    ("aesop", "DgFP8olqCAk", "https://www.instagram.com/reel/DgFP8olqCAk/", "91K views: Festive window displays minimalist mood"),
    ("zarahome", "Df7ANX7oHuA", "https://www.instagram.com/reel/Df7ANX7oHuA/", "3.2M views: Christmas at Alex Eagle's home editorial"),
    ("zarahome", "Df9ZDoiI86q", "https://www.instagram.com/reel/Df9ZDoiI86q/", "548K views: London Christmas Pop-Up interior"),
    ("zarahome", "DfZt6esIJiy", "https://www.instagram.com/reel/DfZt6esIJiy/", "258K views: Architectural concept-store walkthrough"),
    ("zarahome", "DgpDW35ukgw", "https://www.instagram.com/reel/DgpDW35ukgw/", "Music Collection living-room editorial"),
    ("ruggable", "DfVL_fkPNpI", "https://www.instagram.com/reel/DfVL_fkPNpI/", "1.1M views: Hilton Holiday Collection rug showcase"),
    ("ruggable", "DgdWINuTTVE", "https://www.instagram.com/reel/DgdWINuTTVE/", "451K views: Holiday Collection rug design feature"),
    ("ruggable", "DfiaZMyPs1P", "https://www.instagram.com/reel/DfiaZMyPs1P/", "157K views: Festive florals & classic plaids pop-up"),
    ("ruggable", "Dfp_3J8oegO", "https://www.instagram.com/reel/Dfp_3J8oegO/", "147K views: Wool rug styling & sofa pairing"),
]

SCDET_RE = re.compile(r"lavfi\.scd\.time:\s*([0-9.]+)")
try:
    FONT_HDR = ImageFont.truetype("arial.ttf", 14)
    FONT_BDG = ImageFont.truetype("arial.ttf", 11)
except Exception:
    FONT_HDR = FONT_BDG = ImageFont.load_default()


def process_benchmark(item):
    brand, sc, url, note = item
    mp4 = REELS_DIR / f"{brand}_{sc}.mp4"
    if not mp4.exists() or mp4.stat().st_size < 20_000:
        cmd = [
            sys.executable, "-m", "yt_dlp", "--no-warnings", "--no-playlist",
            "--merge-output-format", "mp4", "-f", "bv*[ext=mp4]+ba[ext=m4a]/b[ext=mp4]/bv*+ba/b",
            "--socket-timeout", "20", "--retries", "2",
            "-o", str(REELS_DIR / f"{brand}_{sc}.%(ext)s"), url,
        ]
        try:
            subprocess.run(cmd, capture_output=True, text=True, timeout=60, encoding="utf-8", errors="replace")
        except Exception:
            pass

    if not mp4.exists() or mp4.stat().st_size < 20_000:
        print(f"[MISS] {brand}/{sc}", flush=True)
        return None

    p = subprocess.run(
        ["ffprobe", "-v", "quiet", "-print_format", "json", "-show_format", "-show_streams", str(mp4)],
        capture_output=True, text=True, encoding="utf-8", errors="replace"
    )
    info = json.loads(p.stdout)
    vs = next((s for s in info.get("streams", []) if s.get("codec_type") == "video"), {})
    aus = next((s for s in info.get("streams", []) if s.get("codec_type") == "audio"), None)
    dur = round(float(info.get("format", {}).get("duration") or vs.get("duration") or 0), 2)
    w, h = int(vs.get("width") or 0), int(vs.get("height") or 0)

    clean_cuts = []
    try:
        sc_proc = subprocess.run(
            ["ffmpeg", "-i", str(mp4), "-vf", "fps=6,scale=240:-2,scdet=threshold=14:sc_pass=0", "-f", "null", "-"],
            capture_output=True, text=True, timeout=30, encoding="utf-8", errors="replace"
        )
        cut_times = sorted(set(round(float(m), 2) for m in SCDET_RE.findall(sc_proc.stderr)))
        for t in cut_times:
            if not clean_cuts or t - clean_cuts[-1] >= 0.25:
                clean_cuts.append(t)
    except Exception:
        pass
    num_shots = len(clean_cuts) + 1
    avg_shot_sec = round(dur / max(1, num_shots), 2) if dur > 0 else 0

    sheet_path = SHEETS_16 / f"{brand}_{sc}.jpg"
    if not sheet_path.exists() and dur > 0.5:
        cap = cv2.VideoCapture(str(mp4))
        try:
            fps = float(cap.get(cv2.CAP_PROP_FPS) or 30.0)
            if fps <= 0 or fps > 240:
                fps = 30.0
            nf = int(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0)
            vw = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH) or w or 720)
            vh = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT) or h or 1280)
            tw = 225
            th = max(120, int(round(vh * (tw / max(1, vw)))))
            ts_list = [round(dur * (0.03 + 0.94 * i / 15.0), 2) for i in range(16)]
            frames = []
            for ts in ts_list:
                f_idx = min(max(0, int(ts * fps)), max(0, nf - 1))
                cap.set(cv2.CAP_PROP_POS_FRAMES, f_idx)
                ok, bgr = cap.read()
                if ok and bgr is not None:
                    im = Image.fromarray(cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)).resize((tw, th), Image.Resampling.BILINEAR)
                    frames.append((ts, im))
            if frames:
                cols, rows, pad, hh = 4, (len(frames) + 3) // 4, 4, 28
                sheet = Image.new("RGB", (cols * tw + (cols + 1) * pad, hh + rows * th + (rows + 1) * pad), (15, 16, 20))
                draw = ImageDraw.Draw(sheet)
                draw.text((8, 6), f"{brand}/{sc} | {dur}s | {num_shots} shots ({avg_shot_sec}s/cut) | 16f", fill=(245, 245, 245), font=FONT_HDR)
                for i, (ts, im) in enumerate(frames):
                    r, c = i // cols, i % cols
                    x, y = pad + c * (tw + pad), hh + pad + r * (th + pad)
                    sheet.paste(im, (x, y))
                    draw.rectangle([x + 3, y + 3, x + 76, y + 19], fill=(0, 0, 0))
                    draw.text((x + 6, y + 4), f"#{i+1} {ts:.1f}s", fill=(255, 215, 70), font=FONT_BDG)
                sheet.save(sheet_path, "JPEG", quality=76, optimize=True)
        finally:
            cap.release()

    print(f"[BM OK] {brand}/{sc} | {dur}s | {num_shots} shots ({avg_shot_sec}s/cut)", flush=True)
    return {
        "key": f"{brand}/{sc}", "brand": brand, "shortcode": sc, "url": url, "note": note,
        "duration": dur, "width": w, "height": h, "has_audio": aus is not None,
        "num_shots": num_shots, "avg_shot_sec": avg_shot_sec, "cut_timestamps": clean_cuts[:35],
        "video_path": str(mp4), "sheet_path": str(sheet_path),
    }


def main():
    print(f"=== PROCESSING ALL {len(ALL_BENCHMARKS)} GLOBAL BENCHMARK REELS (16-FRAME 4x4) ===", flush=True)
    out = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:
        for res in ex.map(process_benchmark, ALL_BENCHMARKS):
            if res:
                out.append(res)
    INV_OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"=== BENCHMARK LIBRARY COMPLETE: {len(out)}/{len(ALL_BENCHMARKS)} REELS -> {INV_OUT} ===", flush=True)


if __name__ == "__main__":
    main()
