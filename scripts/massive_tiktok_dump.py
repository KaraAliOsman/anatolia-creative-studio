#!/usr/bin/env python3
r"""
Massive TikTok Full-Channel Dumper & Downloader + Existing Unanalyzed Audit.
Pulls 100% of available video URLs from all Anatolia / rug TikTok channels via yt-dlp --flat-playlist,
downloads every missing .mp4 + .info.json in parallel (6 workers), and reports exact new counts.
"""

import concurrent.futures
import json
import subprocess
from pathlib import Path

BASE = Path(r"c:\Users\alios\Downloads\anatolia_video_factory")
RAW = BASE / "raw"
URLS_DIR = BASE / "urls"

TIKTOK_CHANNELS = [
    ("tt_anatolia_concept_cbba", "https://www.tiktok.com/@anatolia.concept_cbba", True),
    ("tt_anatoliaconcept_s", "https://www.tiktok.com/@anatoliaconcept_s", True),
    ("tt_anatoliaconcept", "https://www.tiktok.com/@anatoliaconcept", False),
    ("tt_anatoliaconcept_lp", "https://www.tiktok.com/@anatoliaconcept_lp", True),
    ("tt_casalfombras", "https://www.tiktok.com/@casalfombras", False),
    ("tt_alfombras_turcas", "https://www.tiktok.com/@alfombras.turcas", False),
    ("tt_mundo_de_alfombras", "https://www.tiktok.com/@mundo_de_alfombras", False),
]


def dump_channel(acc: str, url: str) -> list[tuple[str, str]]:
    cmd = ["py", "-3.14", "-m", "yt_dlp", "--flat-playlist", "--print", "%(id)s\t%(url)s", "--no-warnings", url]
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    out = []
    for ln in res.stdout.splitlines():
        if "\t" in ln:
            vid, vurl = ln.split("\t", 1)
            vid = vid.strip()
            vurl = vurl.strip()
            if vid.isdigit() and vurl.startswith("http"):
                out.append((vid, vurl))
    return out


def dl_one(acc: str, vid: str, vurl: str) -> str:
    dst_dir = RAW / acc
    dst_dir.mkdir(parents=True, exist_ok=True)
    mp4 = dst_dir / f"{vid}.mp4"
    if mp4.exists() and mp4.stat().st_size > 20000:
        return "exists"
    cmd = [
        "py", "-3.14", "-m", "yt_dlp",
        "-f", "bv*[ext=mp4]+ba[ext=m4a]/b[ext=mp4]/b",
        "--merge-output-format", "mp4",
        "--write-info-json",
        "--no-warnings", "--quiet",
        "-o", str(dst_dir / f"{vid}.%(ext)s"),
        vurl,
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=90)
    if res.returncode == 0 and mp4.exists() and mp4.stat().st_size > 20000:
        return "downloaded"
    return "failed"


def main():
    URLS_DIR.mkdir(parents=True, exist_ok=True)
    all_found = {}
    to_dl = []
    for acc, url, people_ok in TIKTOK_CHANNELS:
        print(f"[DUMP] {acc} ({url})...", flush=True)
        try:
            items = dump_channel(acc, url)
        except Exception as e:
            print(f"  ERR {acc}: {e}", flush=True)
            items = []
        if not items:
            print(f"  0 videos found (channel may not exist or empty).", flush=True)
            continue
        existing = {p.stem for p in (RAW / acc).glob("*.mp4")} if (RAW / acc).exists() else set()
        missing = [(acc, vid, vurl) for vid, vurl in items if vid not in existing]
        print(f"  TOTAL={len(items)} | ALREADY_ON_DISK={len(existing)} | NEW_TO_DOWNLOAD={len(missing)}", flush=True)
        all_found[acc] = {"people_allowed": people_ok, "total": len(items), "urls": [u for _, u in items]}
        to_dl.extend(missing)

    (URLS_DIR / "tiktok_massive_dump.json").write_text(json.dumps(all_found, ensure_ascii=False, indent=2), encoding="utf-8")

    if to_dl:
        print(f"\n[DOWNLOADING] {len(to_dl)} NEW TikTok videos (6 parallel workers)...", flush=True)
        ok = fail = 0
        with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
            futs = [ex.submit(dl_one, acc, vid, vurl) for acc, vid, vurl in to_dl]
            for i, fut in enumerate(concurrent.futures.as_completed(futs), 1):
                st = fut.result()
                if st == "downloaded":
                    ok += 1
                elif st == "failed":
                    fail += 1
                if i % 25 == 0 or i == len(to_dl):
                    print(f"  progress {i}/{len(to_dl)} -> ok={ok} fail={fail}", flush=True)
        print(f"=== TIKTOK MASSIVE DOWNLOAD DONE: +{ok} NEW VIDEOS (fail={fail}) ===", flush=True)
    else:
        print("=== TIKTOK ALREADY 100% UP TO DATE ===", flush=True)

    # Report unanalyzed MP4s already on disk
    pv_keys = set()
    pv_dir = BASE / "analysis" / "per_video"
    if pv_dir.exists():
        for p in pv_dir.rglob("*.json"):
            pv_keys.add(f"{p.parent.name}/{p.stem}")
    all_mp4s = [f"{p.parent.name}/{p.stem}" for p in RAW.rglob("*.mp4")]
    missing_pv = [k for k in all_mp4s if k not in pv_keys]
    print(f"DISK SUMMARY -> total_mp4s={len(all_mp4s)} | per_video_analyzed={len(pv_keys)} | unanalyzed_on_disk={len(missing_pv)}", flush=True)


if __name__ == "__main__":
    main()
