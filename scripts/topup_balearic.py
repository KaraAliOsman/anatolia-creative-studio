#!/usr/bin/env python3
import concurrent.futures, json
import taste_music_installer as tmi

cat = json.loads(tmi.CATALOG_OUT.read_text(encoding="utf-8"))
pl = next(p for p in cat["playlists"] if p["id"] == "10_mediterranean_balearic_sunset")
pl["queries"] = [
    "ytsearch15:summer chill house sunset instrumental no copyright",
    "ytsearch15:tropical deep house lounge no copyright music",
    "ytsearch15:mediterranean acoustic guitar chill beat royalty free",
    "ytsearch12:chillout sunset cafe instrumental royalty free",
]
existing = {t["id"] for t in cat["tracks"]}
cands = [c for c in tmi.discover_candidates(pl) if c["id"] not in existing]
print("Found balearic candidates:", len(cands), flush=True)
added = []
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
    futs = [ex.submit(tmi.download_track, pl, c, i + 1) for i, c in enumerate(cands[:15])]
    for f in concurrent.futures.as_completed(futs):
        r = f.result()
        if r and len(added) < 12:
            added.append(r)

cat["tracks"].extend(added)
cat["tracks"].sort(key=lambda x: (x["playlist_id"], -x.get("groove_score", 0), x["rel_path"]))
tmi.CATALOG_OUT.write_text(json.dumps(cat, ensure_ascii=False, indent=2), encoding="utf-8")
total = len(cat["tracks"])
print(f"ADDED {len(added)} -> GRAND TOTAL MUSIC LIBRARY = {total} TRACKS", flush=True)
