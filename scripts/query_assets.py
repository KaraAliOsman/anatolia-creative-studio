#!/usr/bin/env python3
"""
Fast Zero-Context-Waste Asset Query CLI for Opus 5.5 & Production Agents.
Allows any agent to query 1,088+ videos, 201+ unbroken single-take shots, 138+ high-taste
music tracks, and 40+ global benchmark Reels in ONE millisecond command.

Examples:
  py -3.14 scripts/query_assets.py videos --category living_room_reveal --no-text --min-q 8 --no-people --limit 12
  py -3.14 scripts/query_assets.py longshots --min-dur 4.5 --no-people --search marmol
  py -3.14 scripts/query_assets.py music --playlist 01_fashion_house_runway --min-groove 7
  py -3.14 scripts/query_assets.py benchmarks --brand ruggable
  py -3.14 scripts/query_assets.py stats
"""

import argparse
import collections
import json
from pathlib import Path

BASE = Path(r"c:\Users\alios\Downloads\anatolia_video_factory")
CATALOG = BASE / "analysis" / "catalog.json"
LONGSHOTS = BASE / "analysis" / "unbroken_long_shots.json"
MUSIC = BASE / "music_library_pro" / "music_catalog.json"
BENCHMARKS = BASE / "brand_references" / "benchmark_teardowns.json"
INVENTORY = BASE / "inventory.json"


def cmd_stats(_args):
    inv = json.loads(INVENTORY.read_text(encoding="utf-8")) if INVENTORY.exists() else []
    cat = json.loads(CATALOG.read_text(encoding="utf-8")) if CATALOG.exists() else []
    ls = json.loads(LONGSHOTS.read_text(encoding="utf-8")) if LONGSHOTS.exists() else []
    mus = json.loads(MUSIC.read_text(encoding="utf-8")) if MUSIC.exists() else {"playlists": [], "tracks": []}
    bm = json.loads(BENCHMARKS.read_text(encoding="utf-8")) if BENCHMARKS.exists() else []
    uniq_cat = [x for x in cat if not x.get("duplicate_of")]
    print("=== ANATOLIA CREATIVE STUDIO — ASSET INVENTORY ===")
    print(f"Videos on disk (inventory):  {len(inv)} ({sum(1 for x in inv if not x.get('duplicate_of'))} unique)")
    print(f"Vision-analyzed videos:      {len(cat)} ({len(uniq_cat)} unique)")
    print(f"Unbroken long shots (>=3.8s):{len(ls)}")
    print(f"High-taste music tracks:     {len(mus['tracks'])} across {len(mus['playlists'])} playlists")
    print(f"Deconstructed global Reels:  {len(bm)}")
    print("Policy (analyzed unique):", dict(collections.Counter(x["policy_status"] for x in uniq_cat)))
    print("Categories (analyzed unique):", dict(collections.Counter(x["primary_category"] for x in uniq_cat)))


def cmd_videos(args):
    cat = json.loads(CATALOG.read_text(encoding="utf-8"))
    rows = []
    for x in cat:
        if x.get("duplicate_of") and not args.include_dups:
            continue
        if x["policy_status"] == "BLOCKED_HAS_PEOPLE":
            continue
        if args.no_people and x.get("has_people_anywhere") and x["policy_status"] != "USABLE_TRIM_ONLY_NO_PEOPLE":
            continue
        if args.only_100_clean_no_people and x.get("has_people_anywhere"):
            continue
        if args.people_ok_only and not x.get("people_allowed"):
            continue
        if args.account and x["account"] != args.account:
            continue
        if args.category and x["primary_category"] != args.category:
            continue
        if args.no_text and x.get("burned_in_text"):
            continue
        if (x.get("visual_quality") or 0) < args.min_q:
            continue
        if args.search:
            blob = (x.get("summary_es", "") + " " + " ".join(x.get("rug_styles") or []) + " " + " ".join(x.get("dominant_colors") or []) + " " + x["key"]).lower()
            if args.search.lower() not in blob:
                continue
        rows.append(x)
    rows.sort(key=lambda r: (not r.get("burned_in_text"), r.get("visual_quality", 0), r.get("hook_potential", 0)), reverse=True)
    print(f"Found {len(rows)} matching videos (showing top {args.limit}):")
    for r in rows[:args.limit]:
        segs = [s for s in (r.get("usable_segments") or []) if (r["people_allowed"] and not args.no_people) or not s.get("has_people")]
        s_txt = "; ".join(f"{s['start']}-{s['end']}s" for s in segs[:3])
        print(f"- {r['key']} | Q={r['visual_quality']} H={r['hook_potential']} | {r['primary_category']} | {r['duration']}s | {'NO_TXT' if not r.get('burned_in_text') else 'TXT'} | segs=[{s_txt}] | sheet={r['sheet_path']}")
        print(f"    colors={r.get('dominant_colors')} | styles={r.get('rug_styles')} | {r.get('summary_es','')[:130]}")


def cmd_longshots(args):
    ls = json.loads(LONGSHOTS.read_text(encoding="utf-8"))
    rows = []
    for x in ls:
        if args.no_people and x.get("has_people"):
            continue
        if x["span_dur"] < args.min_dur:
            continue
        if x["visual_quality"] < args.min_q:
            continue
        if args.category and x["primary_category"] != args.category:
            continue
        if args.search:
            blob = (x.get("desc", "") + " " + x.get("summary_es", "") + " " + " ".join(x.get("dominant_colors") or []) + " " + " ".join(x.get("rug_styles") or [])).lower()
            if args.search.lower() not in blob:
                continue
        rows.append(x)
    print(f"Found {len(rows)} unbroken single-take shots (showing top {args.limit}):")
    for r in rows[:args.limit]:
        print(f"- {r['key']} | {r['start']}-{r['end']}s ({r['span_dur']}s) | Q={r['visual_quality']} | {r['primary_category']} | {'P_OK' if r['has_people'] else 'CLEAN'} | {r['desc'][:95]}")


def cmd_music(args):
    m = json.loads(MUSIC.read_text(encoding="utf-8"))
    rows = []
    for t in m["tracks"]:
        if args.playlist and t["playlist_id"] != args.playlist:
            continue
        if (t.get("groove_score") or 0) < args.min_groove:
            continue
        if args.search and args.search.lower() not in (t["title"] + " " + t["playlist_name"] + " " + t["use_for"]).lower():
            continue
        rows.append(t)
    rows.sort(key=lambda x: (-x.get("groove_score", 0), x["playlist_id"]))
    print(f"Found {len(rows)} high-taste tracks (showing top {args.limit}):")
    for t in rows[:args.limit]:
        print(f"- [{t['playlist_id']}] BPM~{t['est_bpm']} | groove={t['groove_score']} | best@{t['best_start_sec']}s | {t['title'][:58]}")
        print(f"    path={t['file_path']}")


def cmd_benchmarks(args):
    bm = json.loads(BENCHMARKS.read_text(encoding="utf-8"))
    rows = [b for b in bm if (not args.brand or args.brand.lower() in b["brand"].lower()) and (not args.search or args.search.lower() in json.dumps(b, ensure_ascii=False).lower())]
    print(f"Found {len(rows)} global benchmark Reels:")
    for b in rows[:args.limit]:
        print(f"- {b['key']} | {b['ad_archetype']} | {b['duration']}s ({b['num_shots']} shots, {b['avg_shot_sec']}s/cut)")
        print(f"    Opening: {b['camera_opening_0_2s'][:130]}")
        print(f"    Anatolia: {b['anatolia_adaptation_recipe'][:130]}")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("stats").set_defaults(fn=cmd_stats)

    pv = sub.add_parser("videos")
    pv.add_argument("--account", default="")
    pv.add_argument("--category", default="")
    pv.add_argument("--search", default="")
    pv.add_argument("--min-q", type=int, default=7)
    pv.add_argument("--no-text", action="store_true")
    pv.add_argument("--no-people", action="store_true")
    pv.add_argument("--only-100-clean-no-people", action="store_true")
    pv.add_argument("--people-ok-only", action="store_true")
    pv.add_argument("--include-dups", action="store_true")
    pv.add_argument("--limit", type=int, default=15)
    pv.set_defaults(fn=cmd_videos)

    pl = sub.add_parser("longshots")
    pl.add_argument("--category", default="")
    pl.add_argument("--search", default="")
    pl.add_argument("--min-dur", type=float, default=4.0)
    pl.add_argument("--min-q", type=int, default=7)
    pl.add_argument("--no-people", action="store_true")
    pl.add_argument("--limit", type=int, default=15)
    pl.set_defaults(fn=cmd_longshots)

    pm = sub.add_parser("music")
    pm.add_argument("--playlist", default="")
    pm.add_argument("--search", default="")
    pm.add_argument("--min-groove", type=float, default=0.0)
    pm.add_argument("--limit", type=int, default=15)
    pm.set_defaults(fn=cmd_music)

    pb = sub.add_parser("benchmarks")
    pb.add_argument("--brand", default="")
    pb.add_argument("--search", default="")
    pb.add_argument("--limit", type=int, default=15)
    pb.set_defaults(fn=cmd_benchmarks)

    args = ap.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
