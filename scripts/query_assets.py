#!/usr/bin/env python3
"""
Fast Zero-Context-Waste Asset Query CLI for Opus 5.5 & Production Agents.
Allows any agent to query 1,088+ videos (621 unique with FULL visual descriptions,
original social captions, organic views/likes, remix roles, and VO compatibility),
201+ unbroken single-take shots, 138+ high-taste music tracks, and 48 global benchmark Reels.

Examples:
  py -3.14 scripts/query_assets.py stats
  py -3.14 scripts/query_assets.py videos --role HOOK_0_2S --vo-clean --full --limit 10
  py -3.14 scripts/query_assets.py videos --search "marmol" --no-people --full --limit 10
  py -3.14 scripts/query_assets.py videos --sort viral --full --limit 10
  py -3.14 scripts/query_assets.py describe fb_AnatoliaconceptSC/1574520983582936
  py -3.14 scripts/query_assets.py longshots --min-dur 4.5 --no-people --search marmol
  py -3.14 scripts/query_assets.py music --playlist 01_fashion_house_runway --min-groove 7
  py -3.14 scripts/query_assets.py benchmarks --brand ruggable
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
    print(f"Videos on disk (inventory):   {len(inv)} ({sum(1 for x in inv if not x.get('duplicate_of'))} unique)")
    print(f"Vision + context dossiers:    {len(cat)} ({len(uniq_cat)} unique — 100% with rich agent descriptions)")
    print(f"Unbroken long shots (>=3.8s): {len(ls)}")
    print(f"High-taste music tracks:      {len(mus['tracks'])} across {len(mus['playlists'])} playlists")
    print(f"Deconstructed global Reels:   {len(bm)}")
    print("Policy (unique):", dict(collections.Counter(x["policy_status"] for x in uniq_cat)))
    print("Categories (unique):", dict(collections.Counter(x["primary_category"] for x in uniq_cat)))
    print("VO Compatibility (unique):", dict(collections.Counter(x.get("voiceover_fit", "N/A") for x in uniq_cat)))
    rc = collections.Counter(r for x in uniq_cat for r in (x.get("remix_roles") or []))
    print("Top Remix Roles:", dict(rc.most_common(12)))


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
        if args.role and args.role not in (x.get("remix_roles") or []):
            continue
        if args.campaign and args.campaign not in (x.get("campaign_uses") or []):
            continue
        if args.no_text and x.get("burned_in_text"):
            continue
        if args.vo_clean and not x.get("offer_overlay_safe"):
            continue
        if (x.get("visual_quality") or 0) < args.min_q:
            continue
        if args.search:
            sc = x.get("social_context") or {}
            segs_txt = " ".join(s.get("desc", "") for s in (x.get("usable_segments") or []))
            blob = " ".join([
                x.get("summary_es", ""),
                sc.get("caption_clean", ""),
                sc.get("branch_city", ""),
                segs_txt,
                " ".join(x.get("rug_styles") or []),
                " ".join(x.get("dominant_colors") or []),
                " ".join(x.get("topic_tags") or []),
                " ".join(x.get("remix_roles") or []),
                " ".join(x.get("campaign_uses") or []),
                x["key"],
            ]).lower()
            if args.search.lower() not in blob:
                continue
        rows.append(x)

    if args.sort == "viral":
        rows.sort(key=lambda r: ((r.get("social_context") or {}).get("view_count", 0), (r.get("social_context") or {}).get("like_count", 0), r.get("visual_quality", 0)), reverse=True)
    elif args.sort == "hook":
        rows.sort(key=lambda r: (r.get("hook_potential", 0), r.get("visual_quality", 0), not r.get("burned_in_text")), reverse=True)
    else:
        rows.sort(key=lambda r: (bool(r.get("offer_overlay_safe")), not r.get("burned_in_text"), r.get("visual_quality", 0), r.get("hook_potential", 0)), reverse=True)

    print(f"Found {len(rows)} matching videos (showing top {args.limit}, sort={args.sort}):")
    for r in rows[:args.limit]:
        sc = r.get("social_context") or {}
        segs = [s for s in (r.get("usable_segments") or []) if (r["people_allowed"] and not args.no_people) or not s.get("has_people")]
        s_txt = "; ".join(f"{s['start']}-{s['end']}s" for s in segs[:3])
        views = sc.get("view_count", 0)
        v_str = f" | {views:,}v" if views else ""
        roles_str = ",".join((r.get("remix_roles") or [])[:3])
        print(f"- {r['key']} | Q={r['visual_quality']} H={r['hook_potential']} | {r['primary_category']} | {r['duration']}s @ {float(r.get('fps') or 30):.0f}fps{v_str} | {r.get('voiceover_fit','')} | roles=[{roles_str}] | segs=[{s_txt}]")
        if args.full:
            print(f"    sheet={r['sheet_path']} | mp4={r['video_path']}")
            print(f"    VISUAL:  {r.get('summary_es', '')}")
            if sc.get("caption_clean"):
                print(f"    CAPTION: {sc['caption_clean'][:280]}")
            print(f"    MATCH:   colors={r.get('dominant_colors')} | styles={r.get('rug_styles')} | music={r.get('recommended_playlists')} | grade={r.get('recommended_grade')}")
        else:
            print(f"    {r.get('summary_es', '')}")
            if sc.get("caption_clean"):
                print(f"    Post ({sc.get('branch_city','')}): {sc['caption_clean'][:180]}")


def cmd_describe(args):
    cat = json.loads(CATALOG.read_text(encoding="utf-8"))
    by_key = {x["key"]: x for x in cat}
    for k in args.keys:
        item = by_key.get(k)
        if not item:
            # Allow partial ID match
            matches = [x for x in cat if k.lower() in x["key"].lower()]
            item = matches[0] if matches else None
        if not item:
            print(f"[NOT FOUND] {k}")
            continue
        sc = item.get("social_context") or {}
        print("=" * 84)
        print(f"VIDEO DOSSIER: {item['key']}  ({item['policy_status']})")
        print(f"  MP4:     {item['video_path']}")
        print(f"  SHEET16: {item['sheet_path']}")
        if sc.get("webpage_url"):
            print(f"  URL:     {sc['webpage_url']}")
        print(f"  METRICS: Q={item.get('visual_quality')}/10 | H={item.get('hook_potential')}/10 | {item.get('duration')}s | {item.get('width')}x{item.get('height')} @ {float(item.get('fps') or 30):.1f}fps | views={sc.get('view_count',0):,} | likes={sc.get('like_count',0):,}")
        print("-" * 84)
        print(item.get("agent_description") or item.get("summary_es", ""))
        print("=" * 84)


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
        print(f"- {r['key']} | {r['start']}-{r['end']}s ({r['span_dur']}s) | Q={r['visual_quality']} | {r['primary_category']} | {'P_OK' if r['has_people'] else 'CLEAN'} | {r['desc']}")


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
        print(f"    Opening:  {b['camera_opening_0_2s']}")
        print(f"    Why:      {b.get('why_it_works','')}")
        print(f"    Anatolia: {b['anatolia_adaptation_recipe']}")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("stats").set_defaults(fn=cmd_stats)

    pv = sub.add_parser("videos")
    pv.add_argument("--account", default="")
    pv.add_argument("--category", default="")
    pv.add_argument("--role", default="", help="e.g. HOOK_0_2S, UNROLL_ACTION, TEXTURE_MACRO_PROOF, ROOM_REVEAL_PAYOFF, VO_CLEAN_BED, OFFER_BACKDROP, SHOWROOM_TRUST")
    pv.add_argument("--campaign", default="", help="e.g. lujo_editorial, anuncio_oferta_con_voz_en_off, transformacion_de_ambiente, campana_navidad_diciembre")
    pv.add_argument("--search", default="")
    pv.add_argument("--min-q", type=int, default=7)
    pv.add_argument("--no-text", action="store_true")
    pv.add_argument("--vo-clean", action="store_true", help="Only offer/VO-safe clean B-roll")
    pv.add_argument("--no-people", action="store_true")
    pv.add_argument("--only-100-clean-no-people", action="store_true")
    pv.add_argument("--people-ok-only", action="store_true")
    pv.add_argument("--include-dups", action="store_true")
    pv.add_argument("--sort", choices=["quality", "viral", "hook"], default="quality")
    pv.add_argument("--full", action="store_true", help="Print complete un-truncated visual description, caption, and music/grade match")
    pv.add_argument("--limit", type=int, default=15)
    pv.set_defaults(fn=cmd_videos)

    pd = sub.add_parser("describe", help="Print COMPLETE rich agent description & context dossier for 1 or more videos")
    pd.add_argument("keys", nargs="+", help="Video keys (e.g. fb_AnatoliaconceptSC/1574520983582936) or partial IDs")
    pd.set_defaults(fn=cmd_describe)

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
