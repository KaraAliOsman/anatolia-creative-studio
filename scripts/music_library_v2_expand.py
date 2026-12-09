#!/usr/bin/env python3
"""
Expands music_library_pro/ from 70 tracks -> ~145-160+ high-taste editorial & commercial tracks
across 12 curated playlists (adding 4 new high-taste genres + topping up existing 8 playlists to 12 tracks each).
Strict anti-amateur / anti-sad / anti-corporate filter preserved.
"""

import concurrent.futures
import json
from pathlib import Path
import taste_music_installer as tmi

NEW_PLAYLISTS = [
    {
        "id": "09_minimal_melodic_techno_fashion",
        "name": "Runway Edge — Minimal Melodic Techno & Fashion Pulse",
        "brands_ref": "Loewe · Balenciaga Editorial · Dark Modern",
        "use_for": "Cortes precisos de alta moda, alfombras geométricas/oscuras, lanzamientos audaces.",
        "voiceover_fit": "Excelente con voz sobria y pausas dramáticas",
        "queries": [
            "ytsearch15:Infraction fashion techno minimal beat no copyright",
            "ytsearch15:MokkaMusic dark fashion runway electronic no copyright",
            "ytsearch12:melodic minimal techno instrumental background royalty free",
        ],
        "target_count": 12,
    },
    {
        "id": "10_mediterranean_balearic_sunset",
        "name": "Aegean & Bodrum — Balearic Sunset Organic Chill",
        "brands_ref": "Jacquemus · Anatolia Summer · Outdoor Editorial",
        "use_for": "Tomas en playa, exteriores soleados, terrazas, luz de tarde cálida y aspiracional.",
        "voiceover_fit": "10/10 cálida, luminosa y moderna",
        "queries": [
            "ytsearch15:balearic chill house sunset instrumental no copyright music",
            "ytsearch15:mediterranean organic chillout lounge royalty free music",
            "ytsearch12:ibiza sunset deep lounge instrumental no copyright",
        ],
        "target_count": 12,
    },
    {
        "id": "11_velvet_jazzhop_voiceover_bed",
        "name": "Voiceover Gold — Velvet Jazzhop & Warm Beats",
        "brands_ref": "Ruggable · Zara Home · Guías & Consejos",
        "use_for": "EL MEJOR COLCHÓN MUSICAL PARA VOZ EN OFF: consejos de decoración, medidas, luz blanca vs cálida.",
        "voiceover_fit": "10/10 — Frecuencias limpias en medios que no compiten con la voz",
        "queries": [
            "ytsearch15:massobeats chill aesthetic beat royalty free no copyright",
            "ytsearch15:lukrembo aesthetic chill instrumental no copyright",
            "ytsearch15:velvet jazzhop instrumental beat no copyright music",
        ],
        "target_count": 12,
    },
    {
        "id": "12_percussive_craft_world_groove",
        "name": "Craft & Motion — Rhythmic World & Percussive Groove",
        "brands_ref": "Jaipur Rugs · cc-tapis · Oficio & Desenrollado",
        "use_for": "Desenrollados dinámicos, corte ovalado a medida, lavado vintage, secuencias rápidas al beat.",
        "voiceover_fit": "Muy buena para documentales ágiles de 15-25s",
        "queries": [
            "ytsearch15:afro house percussion groove instrumental no copyright music",
            "ytsearch15:ethnic percussive downtempo beat royalty free music",
            "ytsearch12:tribal organic house rhythm instrumental no copyright",
        ],
        "target_count": 12,
    },
]

EXTRA_TOPUP_QUERIES = {
    "01_fashion_house_runway": ["ytsearch12:luxury fashion house chill beat no copyright"],
    "02_anatolian_organic_house": ["ytsearch15:turkish deep house organic chill instrumental no copyright"],
    "03_editorial_neosoul_rhodes": ["ytsearch12:smooth rhodes neo soul chill beat royalty free"],
    "04_dark_luxury_minimal_pulse": ["ytsearch12:dark minimal luxury commercial instrumental no copyright"],
    "05_modern_cinematic_pulse": ["ytsearch12:modern minimal piano rhythm commercial no copyright"],
    "06_french_bossa_chic": [
        "ytsearch15:bossa nova guitar instrumental royalty free no copyright",
        "ytsearch15:french lounge cafe chill instrumental no copyright",
        "ytsearch12:paris chic jazz guitar instrumental royalty free",
    ],
    "07_dtc_commercial_groove": ["ytsearch12:stylish funk disco commercial background no copyright"],
    "08_december_hotel_jazz": ["ytsearch15:hotel lobby smooth jazz piano trio instrumental no copyright"],
}


def main():
    cat = json.loads(tmi.CATALOG_OUT.read_text(encoding="utf-8"))
    pl_by_id = {p["id"]: p for p in cat["playlists"]}
    for np in NEW_PLAYLISTS:
        if np["id"] not in pl_by_id:
            cat["playlists"].append(np)
            pl_by_id[np["id"]] = np

    existing_ids = {t["id"] for t in cat["tracks"]}
    counts = {p["id"]: sum(1 for t in cat["tracks"] if t["playlist_id"] == p["id"]) for p in cat["playlists"]}

    tasks = []
    # 1) New playlists (target 12 each)
    for np in NEW_PLAYLISTS:
        need = max(0, np["target_count"] - counts.get(np["id"], 0))
        if need <= 0:
            continue
        cands = [c for c in tmi.discover_candidates(np) if c["id"] not in existing_ids]
        print(f"[NEW PL] {np['id']}: {len(cands)} candidates (need {need})", flush=True)
        for off, c in enumerate(cands[:need + 4], counts.get(np["id"], 0) + 1):
            tasks.append((np, c, off))

    # 2) Top up existing 8 playlists to 12 each
    for pid, qlist in EXTRA_TOPUP_QUERIES.items():
        need = max(0, 12 - counts.get(pid, 0))
        if need <= 0:
            continue
        pl = dict(pl_by_id[pid])
        pl["queries"] = qlist
        cands = [c for c in tmi.discover_candidates(pl) if c["id"] not in existing_ids]
        print(f"[TOPUP]  {pid}: {len(cands)} candidates (need {need})", flush=True)
        for off, c in enumerate(cands[:need + 4], counts.get(pid, 0) + 1):
            tasks.append((pl, c, off))

    # Deduplicate task IDs
    uniq_tasks = []
    seen_q = set(existing_ids)
    for pl, c, idx in tasks:
        if c["id"] not in seen_q:
            seen_q.add(c["id"])
            uniq_tasks.append((pl, c, idx))

    print(f"=== DOWNLOADING {len(uniq_tasks)} NEW HIGH-TASTE TRACKS IN PARALLEL ===", flush=True)
    added = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        futs = [ex.submit(tmi.download_track, pl, c, idx) for pl, c, idx in uniq_tasks]
        for fut in concurrent.futures.as_completed(futs):
            res = fut.result()
            if not res:
                continue
            pid = res["playlist_id"]
            if res["id"] not in existing_ids and counts.get(pid, 0) < 12:
                existing_ids.add(res["id"])
                counts[pid] = counts.get(pid, 0) + 1
                added.append(res)

    cat["tracks"].extend(added)
    cat["tracks"].sort(key=lambda x: (x["playlist_id"], -x.get("groove_score", 0), x["rel_path"]))
    tmi.CATALOG_OUT.write_text(json.dumps(cat, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"=== MUSIC LIBRARY V2 COMPLETE: +{len(added)} new | TOTAL = {len(cat['tracks'])} HIGH-TASTE TRACKS ACROSS {len(cat['playlists'])} PLAYLISTS ===", flush=True)
    for p in cat["playlists"]:
        print(f"  - {p['id']}: {counts.get(p['id'], 0)} tracks", flush=True)


if __name__ == "__main__":
    main()
