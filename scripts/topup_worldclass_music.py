#!/usr/bin/env python3
"""Tops up playlists 08 (Ads-Safe Anatolian) and 10 (Ads-Safe Jazz Trio) + 4 iconic missing tracks."""
import concurrent.futures, json, sys
from pathlib import Path

sys.path.insert(0, str(Path(r"c:\Users\alios\Downloads\anatolia_video_factory\scripts")))
import curate_worldclass_music as cwm

TOPUP = [
    ("01_istanbul_anatolian_modern", [
        "Islandman Kaybola",
        "Kadebostany Castle in the Snow instrumental",
        "Valeron Istanbul organic house",
    ]),
    ("04_european_felt_piano_strings", [
        "Nils Frahm Says",
        "Lambert Stay in the Dark piano",
    ]),
    ("05_real_vinyl_jazz_trio", [
        "Ahmad Jamal Poinciana 1958",
        "Bill Evans Waltz for Debby",
        "Chet Baker My Funny Valentine instrumental",
    ]),
    ("07_minimal_analog_architecture", [
        "Kiasmos Looped",
        "Kiasmos Blurred",
    ]),
    ("08_ads_safe_anatolian_organic", [
        "Oud Solo Turkish Maqam instrumental",
        "Baglama Saz solo acoustic instrumental",
        "Kanun Solo Turkish instrumental",
        "Ney Flute Turkish traditional instrumental",
        "Anatolian Sessions instrumental",
        "Farazi Kayra instrumental beat",
        "Istanbul Lounge Oud instrumental",
        "Turkish Acoustic Guitar Instrumental",
        "Persian Setar Solo instrumental",
        "Middle Eastern Oud Cello duet",
    ]),
    ("10_ads_safe_boutique_jazz_lounge", [
        "Jazz Piano Trio Upright Bass instrumental",
        "Gypsy Jazz Acoustic Guitar Trio instrumental",
        "Bossa Nova Nylon Guitar Solo instrumental",
        "French Accordion Guitar Paris instrumental",
        "Upright Bass Jazz Brush Drums trio",
        "Warm Rhodes Neo Soul Chords instrumental",
        "Smooth Double Bass Piano Lounge Trio",
        "Acoustic Guitar Jazz Standards Trio",
    ]),
]

def main():
    cat = json.loads(cwm.CATALOG_OUT.read_text(encoding="utf-8"))
    pl_by_id = {p["id"]: p for p in cwm.PLAYLISTS}
    seen = {t["id"] for t in cat["tracks"]}
    existing_counts = {}
    for t in cat["tracks"]:
        existing_counts[t["playlist_id"]] = existing_counts.get(t["playlist_id"], 0) + 1

    tasks = []
    for pl_id, qs in TOPUP:
        pl = pl_by_id[pl_id]
        base_idx = existing_counts.get(pl_id, 0) + 10
        for offset, q in enumerate(qs):
            tasks.append((pl, base_idx + offset, q))

    added = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        futs = {ex.submit(cwm.download_query, pl, idx, q): (pl["id"], q) for pl, idx, q in tasks}
        for fut in concurrent.futures.as_completed(futs):
            pl_id, q = futs[fut]
            try:
                rec = fut.result()
                if rec and rec["id"] not in seen:
                    seen.add(rec["id"])
                    cat["tracks"].append(rec)
                    added += 1
                    print(f"  + [{pl_id}] {rec['title'][:60]} ({rec['duration']}s, {rec['spectral_warmth_hz']}Hz)", flush=True)
            except Exception:
                pass

    cat["tracks"].sort(key=lambda x: (x["playlist_id"], Path(x["file_path"]).name))
    for pm in cat["playlists"]:
        pm["count"] = sum(1 for t in cat["tracks"] if t["playlist_id"] == pm["id"])
    cwm.CATALOG_OUT.write_text(json.dumps(cat, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\n=== TOPUP COMPLETE: +{added} tracks -> TOTAL {len(cat['tracks'])} WORLD-CLASS TRACKS ===", flush=True)
    for pm in cat["playlists"]:
        print(f"  {pm['id']:35s}: {pm['count']:2d} tracks")

if __name__ == "__main__":
    main()
