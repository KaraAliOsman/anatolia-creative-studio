#!/usr/bin/env python3
"""Parallel yt-dlp bulk downloader for JSON maps of {account: [urls]}."""
import concurrent.futures, json, re, subprocess, sys
from pathlib import Path

BASE = Path(r"c:\Users\alios\Downloads\anatolia_video_factory")
RAW = BASE / "raw"

def extract_id(url: str) -> str:
    m = re.search(r"/(?:reel|reels|videos|video|p)/([A-Za-z0-9_-]+)", url)
    return m.group(1) if m else ""

def dl_one(args):
    acc, url, vid_id = args
    out_dir = RAW / acc
    out_dir.mkdir(parents=True, exist_ok=True)
    if vid_id and (out_dir / f"{vid_id}.mp4").exists() and (out_dir / f"{vid_id}.mp4").stat().st_size > 20000:
        return ("skip", acc, vid_id)
    cmd = [
        "py", "-3.14", "-m", "yt_dlp",
        "--no-warnings", "--ignore-errors", "--no-playlist",
        "--write-info-json",
        "-f", "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best",
        "--merge-output-format", "mp4",
        "-o", str(out_dir / "%(id)s.%(ext)s"),
        url,
    ]
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=90)
        if r.returncode == 0:
            return ("ok", acc, vid_id or url)
        return ("fail", acc, vid_id or url)
    except Exception:
        return ("timeout", acc, vid_id or url)

def main():
    json_path = Path(sys.argv[1])
    workers = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    data = json.loads(json_path.read_text(encoding="utf-8"))
    jobs = []
    seen = set()
    for acc, urls in data.items():
        existing = {p.stem for p in (RAW / acc).glob("*.mp4")} if (RAW / acc).exists() else set()
        for u in urls:
            vid_id = extract_id(u)
            if (acc, vid_id) in seen:
                continue
            if vid_id:
                seen.add((acc, vid_id))
            if vid_id and vid_id in existing:
                continue
            jobs.append((acc, u, vid_id))
    print(f"=== BULK DOWNLOAD {json_path.name}: {len(jobs)} NEW URLs to fetch (workers={workers}) ===", flush=True)
    if not jobs:
        return
    counts = {"ok": 0, "skip": 0, "fail": 0, "timeout": 0}
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
        for i, res in enumerate(ex.map(dl_one, jobs), 1):
            counts[res[0]] = counts.get(res[0], 0) + 1
            if i % 15 == 0 or i == len(jobs):
                print(f"  progress {i}/{len(jobs)} -> {counts}", flush=True)
    print(f"=== DONE {json_path.name}: {counts} ===", flush=True)

if __name__ == "__main__":
    main()
