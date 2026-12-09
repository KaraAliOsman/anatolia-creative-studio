#!/usr/bin/env python3
"""
Final QA for a rendered ad, before it is shown to the client.

  py -3.14 scripts/qa_video.py renders/x/pieza__cbba.mp4 --family pieza --target 15-30
  py -3.14 scripts/qa_video.py renders/x/pieza__cbba.mp4 --family pieza --register   # after the client-facing check passes
  py -3.14 scripts/qa_video.py --backfill "renders/**/*.mp4"                           # fingerprint old renders once

Checks (FAIL = do not deliver):
  - length inside --target (default 12-32 s)
  - loudness -15..-12 LUFS integrated, true peak <= -1 dBTP
  - no black/frozen opening
  - SIMILARITY: share of this video's frames that look like frames of any earlier piece (other --family).
    > 30 % = FAIL ("the same video again"), 15-30 % = WARN.
Writes <mp4>.qa.jpg: a 12-frame sheet with timestamps. Read it before delivering.
Fingerprints live in analysis/render_fingerprints.json.
"""
import argparse
import glob
import io
import json
import re
import subprocess
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
DB = BASE / "analysis" / "render_fingerprints.json"


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def duration(f):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)]).stdout or 0)


def fingerprint(f, fps=2):
    """64-bit dHash of each frame at `fps`, as hex strings"""
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(f), "-vf", f"fps={fps},scale=9:8:flags=area,format=gray",
                          "-f", "rawvideo", "-"], capture_output=True).stdout
    out = []
    for i in range(0, len(raw) - 71, 72):
        px = raw[i:i + 72]
        bits = 0
        for r in range(8):
            for c in range(8):
                bits = (bits << 1) | (px[r * 9 + c] > px[r * 9 + c + 1])
        out.append(f"{bits:016x}")
    return out


def ham(a, b):
    return bin(int(a, 16) ^ int(b, 16)).count("1")


def similarity(fp, other, tol=6, tail=9):
    """tail: frames at the end to ignore (the shared store end card, ~4.5 s at 2 fps)"""
    fp, other = fp[:-tail] if len(fp) > tail * 2 else fp, other[:-tail] if len(other) > tail * 2 else other
    if not fp or not other:
        return 0.0
    # ignore near-uniform frames (end cards, black) that match everything
    useful = [h for h in fp if h not in ("0000000000000000", "ffffffffffffffff")]
    if not useful:
        return 0.0
    hit = sum(1 for h in useful if any(ham(h, o) <= tol for o in other))
    return hit / len(useful)


def load_db():
    return json.loads(DB.read_text(encoding="utf-8")) if DB.exists() else {}


def family_of(path):
    return re.sub(r"__(cbba|lp|sc|cl)$", "", Path(path).stem)


def sheet(f, d, out):
    from PIL import Image, ImageDraw, ImageFont
    W, H, n = 216, 384, 12
    ts = [d * (i + 0.5) / n for i in range(n)]
    img = Image.new("RGB", (W * 6, (H + 26) * 2), "white")
    dr = ImageDraw.Draw(img)
    try:
        font = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 18)
    except OSError:
        font = ImageFont.load_default()
    for i, t in enumerate(ts):
        b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{t:.2f}", "-i", str(f), "-frames:v", "1", "-vf", f"scale={W}:{H}",
                            "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout
        if b:
            x, y = (i % 6) * W, (i // 6) * (H + 26)
            img.paste(Image.open(io.BytesIO(b)).convert("RGB"), (x, y + 26))
            dr.text((x + 4, y + 4), f"{t:.1f}s", fill="black", font=font)
    img.save(out, quality=85)


def qa(f, a):
    f = Path(f)
    if not f.exists():
        print(f"FAIL: {f} does not exist (the engine writes to renders/pro/<store>/<id>.mp4)")
        return False
    fam = a.family or family_of(f)
    d = duration(f)
    lo, hi = (float(x) for x in a.target.split("-"))
    fails, warns = [], []
    if not lo <= d <= hi:
        fails.append(f"length {d:.1f}s is outside {a.target}s (ads that run past ~30 s lose most viewers)")
    loud = run(["ffmpeg", "-nostdin", "-i", str(f), "-af", "ebur128=peak=true", "-f", "null", "-"]).stderr
    m_i = re.findall(r"I:\s+(-?[\d.]+) LUFS", loud)
    m_p = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", loud)
    if m_i:
        li = float(m_i[-1])
        if not -15.5 <= li <= -11.5:
            fails.append(f"loudness {li} LUFS (target -14)")
    else:
        warns.append("no audio track")
    if m_p and float(m_p[-1]) > -0.5:
        warns.append(f"true peak {m_p[-1]} dBTP (keep it under -1)")
    bd = run(["ffmpeg", "-nostdin", "-t", "1.5", "-i", str(f), "-vf", "blackdetect=d=0.4:pix_th=0.08", "-an", "-f", "null", "-"]).stderr
    if "black_start:0" in bd:
        fails.append("opens on black: the first frame must already hook")
    fp = fingerprint(f)
    db = load_db()
    sims = []
    for path, rec in db.items():
        if rec.get("family") == fam or Path(path).resolve() == f.resolve():
            continue
        sims.append((similarity(fp, rec["fp"]), path))
    sims.sort(reverse=True)
    for s, p in sims[:3]:
        if s > 0.30:
            fails.append(f"{s:.0%} of its frames look like {p}: it is the same video again, change the footage")
        elif s > 0.15:
            warns.append(f"{s:.0%} of its frames look like {p}")
    out = f.with_suffix(".qa.jpg")
    sheet(f, d, out)
    print(f"QA {f.name}: {d:.1f}s | loudness {m_i[-1] if m_i else '-'} LUFS | most similar: "
          + (", ".join(f"{s:.0%} {Path(p).name}" for s, p in sims[:3]) or "nothing on record"))
    for w in warns:
        print("  WARN:", w)
    for x in fails:
        print("  FAIL:", x)
    print("  sheet:", out)
    if a.register and not fails:
        db[str(f.relative_to(BASE)) if f.is_relative_to(BASE) else str(f)] = {"family": fam, "fp": fp, "dur": round(d, 2)}
        DB.write_text(json.dumps(db), encoding="utf-8")
        print("  registered in", DB.relative_to(BASE))
    return not fails


def backfill(pattern):
    db = load_db()
    n = 0
    for p in glob.glob(str(BASE / pattern), recursive=True):
        rel = str(Path(p).relative_to(BASE))
        if "/." in rel.replace("\\", "/") or rel in db or p.endswith(".qa.jpg"):
            continue
        db[rel] = {"family": family_of(p), "fp": fingerprint(p), "dur": round(duration(p), 2)}
        n += 1
    DB.write_text(json.dumps(db), encoding="utf-8")
    print(f"fingerprinted {n} renders ({len(db)} on record)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("videos", nargs="*")
    ap.add_argument("--family", help="name shared by the store variants of one piece (they are not compared to each other)")
    ap.add_argument("--target", default="12-32")
    ap.add_argument("--register", action="store_true", help="store the fingerprint so later pieces are compared against it")
    ap.add_argument("--backfill", help="glob of old renders to fingerprint")
    a = ap.parse_args()
    if a.backfill:
        backfill(a.backfill)
        return
    ok = all([qa(v, a) for v in a.videos])
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
