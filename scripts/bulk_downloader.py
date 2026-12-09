#!/usr/bin/env python3
"""
Automated round-robin bulk video downloader for Anatolia & Carpet pages (FB + IG).
Uses yt-dlp via Python module (avoids Windows App Control blocking unsigned .exe shims).
Supports resuming, concurrency, round-robin fairness across accounts, and backoff.
"""

import argparse
import concurrent.futures
import json
import os
import random
import subprocess
import sys
import threading
import time
from pathlib import Path

BASE_DIR = Path(r"c:\Users\alios\Downloads\anatolia_video_factory")
DOWNLOADS_DIR = Path(r"c:\Users\alios\Downloads")
RAW_DIR = BASE_DIR / "raw"
URLS_DIR = BASE_DIR / "urls"
MANIFEST_PATH = BASE_DIR / "download_manifest.json"

ACCOUNT_POLICIES = {
    # Facebook pages - PEOPLE ALLOWED
    "fb_anatoliabolivia": {
        "platform": "facebook",
        "source_url": "https://www.facebook.com/anatoliabolivia",
        "people_allowed": True,
        "brand_group": "anatolia_bolivia",
    },
    "fb_AnatoliaconceptSC": {
        "platform": "facebook",
        "source_url": "https://www.facebook.com/AnatoliaconceptSC/",
        "people_allowed": True,
        "brand_group": "anatolia_bolivia",
    },
    "fb_anatoliaconcept_lp": {
        "platform": "facebook",
        "source_url": "https://www.facebook.com/anatoliaconcept.lp/",
        "people_allowed": True,
        "brand_group": "anatolia_bolivia",
    },
    # Anatolia Bolivia IG mirrors - PEOPLE ALLOWED
    "ig_anatoliaconcept_cbba": {
        "platform": "instagram",
        "source_url": "https://www.instagram.com/anatoliaconcept_cbba/",
        "people_allowed": True,
        "brand_group": "anatolia_bolivia",
        "json_file": "ig_anatoliaconcept_cbba.json",
    },
    "ig_anatolia_santacruz": {
        "platform": "instagram",
        "source_url": "https://www.instagram.com/anatolia_santacruz/",
        "people_allowed": True,
        "brand_group": "anatolia_bolivia",
        "json_file": "ig_anatolia_santacruz.json",
    },
    "ig_anatoliaconcept_lapaz": {
        "platform": "instagram",
        "source_url": "https://www.instagram.com/anatoliaconcept_lapaz/",
        "people_allowed": True,
        "brand_group": "anatolia_bolivia",
        "json_file": "ig_anatoliaconcept_lapaz.json",
    },
    # Instagram pages - NO PEOPLE ALLOWED
    "ig_casalfombras": {
        "platform": "instagram",
        "source_url": "https://www.instagram.com/casalfombras/",
        "people_allowed": False,
        "brand_group": "no_people_ig",
        "json_file": "ig_casalfombras.json",
    },
    "ig_alfombras_turcas": {
        "platform": "instagram",
        "source_url": "https://www.instagram.com/alfombras.turcas/",
        "people_allowed": False,
        "brand_group": "no_people_ig",
        "json_file": "ig_alfombras.turcas.json",
    },
    "ig_mundo_de_alfombras": {
        "platform": "instagram",
        "source_url": "https://www.instagram.com/mundo_de_alfombras/",
        "people_allowed": False,
        "brand_group": "no_people_ig",
        "json_file": "ig_mundo_de_alfombras.json",
    },
    # TikTok pages - Anatolia Concept (PEOPLE ALLOWED)
    "tt_anatoliaconcept_s": {
        "platform": "tiktok",
        "source_url": "https://www.tiktok.com/@anatoliaconcept_s",
        "people_allowed": True,
        "brand_group": "anatolia_tiktok",
    },
    "tt_anatolia_concept_cbba": {
        "platform": "tiktok",
        "source_url": "https://www.tiktok.com/@anatolia.concept_cbba",
        "people_allowed": True,
        "brand_group": "anatolia_tiktok",
    },
    "tt_anatoliaconcept": {
        "platform": "tiktok",
        "source_url": "https://www.tiktok.com/@anatoliaconcept",
        "people_allowed": False,
        "brand_group": "no_people_peru_tt",
    },
}

lock = threading.Lock()
stats = {"ok": 0, "skipped": 0, "failed": 0, "rate_limited": 0}


def load_queue_from_ig_jsons(max_per_account: int) -> dict[str, list[dict]]:
    per_account: dict[str, list[dict]] = {}
    for acc, cfg in ACCOUNT_POLICIES.items():
        jf = cfg.get("json_file")
        if not jf:
            continue
        p = DOWNLOADS_DIR / jf
        if not p.exists():
            continue
        data = json.loads(p.read_text(encoding="utf-8"))
        items = data.get("items", [])
        # Sort by play count desc then recency so we grab best + newest mix,
        # actually interleave newest & top played for maximum variety!
        by_recent = list(items)
        by_plays = sorted(items, key=lambda x: (x.get("play") or 0), reverse=True)
        seen = set()
        merged = []
        for a, b in zip(by_recent, by_plays):
            for it in (a, b):
                sc = it.get("sc")
                if sc and sc not in seen:
                    seen.add(sc)
                    merged.append(it)
        for it in by_recent:
            sc = it.get("sc")
            if sc and sc not in seen:
                seen.add(sc)
                merged.append(it)

        tasks = []
        for it in merged[:max_per_account]:
            sc = it["sc"]
            tasks.append({
                "account": acc,
                "id": sc,
                "url": f"https://www.instagram.com/reel/{sc}/",
                "people_allowed": cfg["people_allowed"],
                "platform": cfg["platform"],
                "caption": (it.get("cap") or "")[:500],
                "plays": it.get("play"),
                "likes": it.get("likes"),
                "orig_dur": it.get("dur"),
            })
        per_account[acc] = tasks
    return per_account


def load_queue_from_url_files(max_per_account: int) -> dict[str, list[dict]]:
    per_account: dict[str, list[dict]] = {}
    if not URLS_DIR.exists():
        return per_account
    for jf in sorted(URLS_DIR.glob("*.json")):
        try:
            data = json.loads(jf.read_text(encoding="utf-8"))
        except Exception as e:
            print(f"[WARN] Failed reading {jf}: {e}", flush=True)
            continue
        if isinstance(data, dict):
            for acc, urls in data.items():
                if acc not in ACCOUNT_POLICIES:
                    continue
                cfg = ACCOUNT_POLICIES[acc]
                tasks = per_account.setdefault(acc, [])
                seen = {t["url"] for t in tasks}
                for u in urls:
                    url = u if isinstance(u, str) else u.get("url", "")
                    if not url or url in seen:
                        continue
                    seen.add(url)
                    # Extract clean ID
                    clean = url.split("?")[0].rstrip("/")
                    vid_id = clean.split("/")[-1]
                    tasks.append({
                        "account": acc,
                        "id": vid_id,
                        "url": url,
                        "people_allowed": cfg["people_allowed"],
                        "platform": cfg["platform"],
                        "caption": u.get("caption", "") if isinstance(u, dict) else "",
                    })
                per_account[acc] = tasks[:max_per_account]
    return per_account


def interleave_round_robin(per_account: dict[str, list[dict]]) -> list[dict]:
    accounts = list(per_account.keys())
    idx = {a: 0 for a in accounts}
    result = []
    while True:
        progressed = False
        for a in accounts:
            if idx[a] < len(per_account[a]):
                result.append(per_account[a][idx[a]])
                idx[a] += 1
                progressed = True
        if not progressed:
            break
    return result


def already_downloaded(out_dir: Path, vid_id: str) -> Path | None:
    for ext in (".mp4", ".mkv", ".webm", ".mov"):
        p = out_dir / f"{vid_id}{ext}"
        if p.exists() and p.stat().st_size > 20_000:
            return p
    # Also check glob in case yt-dlp named by its extracted id
    for p in out_dir.glob(f"*{vid_id}*.mp4"):
        if p.stat().st_size > 20_000:
            return p
    return None


def download_one(task: dict, delay_range: tuple[float, float]) -> dict:
    acc = task["account"]
    vid_id = task["id"]
    url = task["url"]
    out_dir = RAW_DIR / acc
    out_dir.mkdir(parents=True, exist_ok=True)

    existing = already_downloaded(out_dir, vid_id)
    if existing:
        with lock:
            stats["skipped"] += 1
        task["status"] = "skipped"
        task["file"] = str(existing)
        return task

    # Gentle random jitter to avoid hammering endpoints
    time.sleep(random.uniform(*delay_range))

    out_tmpl = str(out_dir / f"{vid_id}.%(ext)s")
    cmd = [
        sys.executable, "-m", "yt_dlp",
        "--no-warnings",
        "--no-playlist",
        "--merge-output-format", "mp4",
        "-f", "bv*[ext=mp4]+ba[ext=m4a]/b[ext=mp4]/bv*+ba/b",
        "--write-info-json",
        "--no-write-playlist-metafiles",
        "--socket-timeout", "25",
        "--retries", "2",
        "-o", out_tmpl,
        url,
    ]

    for attempt in range(2):
        try:
            proc = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=90,
                encoding="utf-8",
                errors="replace",
            )
            found = already_downloaded(out_dir, vid_id)
            if proc.returncode == 0 and found:
                with lock:
                    stats["ok"] += 1
                    print(f"[OK {stats['ok']}] {acc}/{vid_id} ({found.stat().st_size/1e6:.1f} MB)", flush=True)
                task["status"] = "ok"
                task["file"] = str(found)
                return task
            err = (proc.stderr or proc.stdout or "").strip()
            if "429" in err or "rate-limit" in err.lower() or "login required" in err.lower():
                with lock:
                    stats["rate_limited"] += 1
                if attempt == 0 and "429" in err:
                    time.sleep(8 + random.uniform(2, 6))
                    continue
                task["status"] = "rate_limited"
                task["error"] = err[-300:]
                print(f"[RATE/AUTH] {acc}/{vid_id}: {err.splitlines()[-1] if err else 'unknown'}", flush=True)
                return task
            task["status"] = "failed"
            task["error"] = err[-300:]
            with lock:
                stats["failed"] += 1
                print(f"[FAIL] {acc}/{vid_id}: {err.splitlines()[-1] if err else 'unknown'}", flush=True)
            return task
        except subprocess.TimeoutExpired:
            task["status"] = "timeout"
            with lock:
                stats["failed"] += 1
                print(f"[TIMEOUT] {acc}/{vid_id}", flush=True)
            return task
        except Exception as e:
            task["status"] = "failed"
            task["error"] = str(e)
            with lock:
                stats["failed"] += 1
                print(f"[ERR] {acc}/{vid_id}: {e}", flush=True)
            return task
    return task


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", choices=["ig_json", "url_files", "all"], default="all")
    ap.add_argument("--accounts", nargs="*", help="Filter specific account keys")
    ap.add_argument("--max-per-account", type=int, default=35)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--min-delay", type=float, default=0.4)
    ap.add_argument("--max-delay", type=float, default=1.4)
    args = ap.parse_args()

    RAW_DIR.mkdir(parents=True, exist_ok=True)
    URLS_DIR.mkdir(parents=True, exist_ok=True)

    per_account: dict[str, list[dict]] = {}
    if args.source in ("ig_json", "all"):
        for acc, items in load_queue_from_ig_jsons(args.max_per_account).items():
            per_account.setdefault(acc, []).extend(items)
    if args.source in ("url_files", "all"):
        for acc, items in load_queue_from_url_files(args.max_per_account).items():
            existing_urls = {x["url"] for x in per_account.get(acc, [])}
            per_account.setdefault(acc, []).extend([x for x in items if x["url"] not in existing_urls])

    if args.accounts:
        per_account = {k: v for k, v in per_account.items() if k in args.accounts}

    # Trim each account to max_per_account
    for acc in list(per_account.keys()):
        per_account[acc] = per_account[acc][:args.max_per_account]

    queue = interleave_round_robin(per_account)
    print(f"=== BULK DOWNLOADER START: {len(queue)} total videos across {len(per_account)} accounts ===", flush=True)
    for acc, items in per_account.items():
        pol = "PEOPLE_OK" if ACCOUNT_POLICIES[acc]["people_allowed"] else "NO_PEOPLE"
        print(f"  - {acc} ({pol}): {len(items)} queued", flush=True)

    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as ex:
        futs = [ex.submit(download_one, t, (args.min_delay, args.max_delay)) for t in queue]
        for fut in concurrent.futures.as_completed(futs):
            results.append(fut.result())

    # Merge into manifest
    prev = {}
    if MANIFEST_PATH.exists():
        try:
            prev_list = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
            prev = {f"{x['account']}/{x['id']}": x for x in prev_list}
        except Exception:
            pass
    for r in results:
        prev[f"{r['account']}/{r['id']}"] = r
    MANIFEST_PATH.write_text(json.dumps(list(prev.values()), ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"=== DONE: ok={stats['ok']} skipped={stats['skipped']} failed={stats['failed']} rate_limited={stats['rate_limited']} ===", flush=True)


if __name__ == "__main__":
    main()
