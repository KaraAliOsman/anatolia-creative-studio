#!/usr/bin/env python3
"""
Top-up pass to ensure every single one of the 6 luxury playlists has 10+ tracks (60+ total).
Reuses music_library_installer helpers and merges cleanly into music_catalog.json.
"""

import concurrent.futures
import json
from pathlib import Path
import music_library_installer as mli

TOPUP_QUERIES = {
    "01_quiet_luxury_piano_cello": [
        "ytsearch12:sad soft solo piano instrumental no copyright music",
        "ytsearch10:cello strings minimalist film score royalty free",
    ],
    "02_anatolian_oud_organic_lounge": [
        "ytsearch12:middle eastern acoustic oud instrumental royalty free",
        "ytsearch10:mediterranean chill guitar oud no copyright music",
    ],
    "04_warm_acoustic_home_story": [
        "ytsearch12:cozy aesthetic lofi acoustic guitar no copyright music",
        "ytsearch10:soft folk guitar background vlog royalty free",
    ],
    "06_holiday_jazz_french_editorial": [
        "ytsearch15:jazz piano instrumental royalty free no copyright",
        "ytsearch15:french accordion cafe jazz instrumental no copyright",
        "ytsearch15:bossa nova luxury cafe lounge instrumental no copyright",
        "ytsearch12:winter piano jazz instrumental no copyright",
    ],
}

def main():
    cat = json.loads(mli.CATALOG_OUT.read_text(encoding="utf-8"))
    pl_by_id = {p["id"]: p for p in cat["playlists"]}
    existing_ids = {t["id"] for t in cat["tracks"]}
    counts = {p["id"]: sum(1 for t in cat["tracks"] if t["playlist_id"] == p["id"]) for p in cat["playlists"]}

    tasks = []
    for pl_id, queries in TOPUP_QUERIES.items():
        need = max(0, 10 - counts.get(pl_id, 0))
        if need == 0:
            continue
        pl = dict(pl_by_id[pl_id])
        pl["queries"] = queries
        cands = [c for c in mli.discover_candidates(pl) if c["id"] not in existing_ids]
        print(f"Topup {pl_id}: need={need}, candidates={len(cands)}", flush=True)
        start_idx = counts.get(pl_id, 0) + 1
        for offset, c in enumerate(cands[:need + 4]):
            tasks.append((pl, c, start_idx + offset))

    added = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        futs = [ex.submit(mli.download_track, pl, c, idx) for pl, c, idx in tasks]
        for fut in concurrent.futures.as_completed(futs):
            res = fut.result()
            if res and res["id"] not in existing_ids and counts[res["playlist_id"]] < 10:
                existing_ids.add(res["id"])
                counts[res["playlist_id"]] += 1
                added.append(res)

    cat["tracks"].extend(added)
    cat["tracks"].sort(key=lambda x: (x["playlist_id"], x["rel_path"]))
    mli.CATALOG_OUT.write_text(json.dumps(cat, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"=== TOPUP DONE: +{len(added)} tracks | TOTAL LIBRARY = {len(cat['tracks'])} TRACKS ===", flush=True)
    for k, v in counts.items():
        print(f"  - {k}: {v} tracks", flush=True)

if __name__ == "__main__":
    main()
