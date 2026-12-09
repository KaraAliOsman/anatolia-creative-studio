#!/usr/bin/env python3
"""
Builds and renders 3 slow, breathable, coherent 3-Act Cinema Commercials
using ONLY verified unbroken single-take shots (>= 4.8s) + REAL curated music tracks.
"""

import json
import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(r"c:\Users\alios\Downloads\anatolia_video_factory")
MUSIC_CAT = json.loads((BASE_DIR / "music_library" / "music_catalog.json").read_text(encoding="utf-8"))
STORIES_DIR = BASE_DIR / "cinema_stories"
STORIES_DIR.mkdir(exist_ok=True)


def pick_track(pl_id: str, keyword: str = ""):
    tracks = [t for t in MUSIC_CAT["tracks"] if t["playlist_id"] == pl_id]
    if keyword:
        for t in tracks:
            if keyword.lower() in t["title"].lower() or keyword.lower() in t["rel_path"].lower():
                return t
    return tracks[0]


t_piano = pick_track("01_quiet_luxury_piano_cello", "Minimal_Piano_And_Cello")
t_oud = pick_track("02_anatolian_oud_organic_lounge", "Turkish_Bath")
t_dark = pick_track("03_dark_luxury_cinematic_ambient", "Copyright_Free_Ambient_Music_Minimal")

STORIES = [
    {
        "output_name": "CINEMA_01_EL_SILENCIO_DE_UNA_SALA_Quiet_Luxury",
        "grade": "zara_golden_editorial",
        "caption_style": "editorial_serif",
        "dissolve_dur": 0.85,
        "music_path": t_piano["file_path"],
        "music_start": t_piano["best_start_sec"],
        "scenes": [
            {
                "key": "fb_AnatoliaconceptSC/1649910816557600",
                "start": 2.4, "end": 7.2, "speed": 0.84, "has_people": False,
                "kicker": "I · Presencia",
                "caption": "Una sala no cambia con más muebles.",
            },
            {
                "key": "tt_anatoliaconcept_s/7637924755328273684",
                "start": 0.5, "end": 6.8, "speed": 0.88, "has_people": False,
                "kicker": "II · Equilibrio",
                "caption": "Cambia con la textura que une todo el espacio.",
            },
            {
                "key": "fb_anatoliabolivia/569306829336455",
                "start": 0.8, "end": 8.0, "speed": 0.90, "has_people": False,
                "kicker": "III · Calma",
                "caption": "Diseño turco pensado para vivirse despacio.",
            },
        ],
        "endcard": {
            "brand": "ANATOLIA CONCEPT",
            "tagline": "El alma de tu espacio",
            "cities": "Cochabamba  ·  Santa Cruz  ·  La Paz",
            "offer_line": "Asesoría personalizada en showroom",
        },
    },
    {
        "output_name": "CINEMA_02_OFICIO_Y_ALMA_TURCA_Heritage",
        "grade": "jaipur_warm_heritage",
        "caption_style": "cinema_gold",
        "dissolve_dur": 0.85,
        "music_path": t_oud["file_path"],
        "music_start": t_oud["best_start_sec"],
        "scenes": [
            {
                "key": "tt_anatoliaconcept/7626900505473731861",
                "start": 1.0, "end": 7.4, "speed": 0.90, "has_people": False,
                "kicker": "I · Origen",
                "caption": "Hay piezas que nunca pasan de moda.",
            },
            {
                "key": "tt_anatoliaconcept/7626900505473731861",
                "start": 12.0, "end": 18.6, "speed": 0.90, "has_people": False,
                "kicker": "II · Oficio",
                "caption": "Cada detalle guarda siglos de tradición turca.",
            },
            {
                "key": "ig_mundo_de_alfombras/Cu-oKPFJLq4",
                "start": 51.0, "end": 58.2, "speed": 0.90, "has_people": False,
                "kicker": "III · Legado",
                "caption": "Arte textil hecho para acompañarte por décadas.",
            },
        ],
        "endcard": {
            "brand": "ANATOLIA CONCEPT",
            "tagline": "Tradición turca en tu hogar",
            "cities": "Cochabamba  ·  Santa Cruz  ·  La Paz",
            "offer_line": "Piezas únicas de colección",
        },
    },
    {
        "output_name": "CINEMA_03_MARMOL_Y_ORO_Dark_Luxury",
        "grade": "rh_dark_luxury",
        "caption_style": "nordic_clean",
        "dissolve_dur": 0.85,
        "music_path": t_dark["file_path"],
        "music_start": t_dark["best_start_sec"],
        "scenes": [
            {
                "key": "tt_anatoliaconcept/7713418644394413333",
                "start": 6.2, "end": 11.2, "speed": 0.84, "has_people": False,
                "kicker": "Colección Nocturna",
                "caption": "El verdadero lujo nunca levanta la voz.",
            },
            {
                "key": "ig_alfombras_turcas/DaeBzg-D5mT",
                "start": 3.0, "end": 8.0, "speed": 0.84, "has_people": False,
                "kicker": "Mármol & Oro",
                "caption": "Contraste sobrio que transforma tu comedor.",
            },
            {
                "key": "ig_alfombras_turcas/DaeBzg-D5mT",
                "start": 13.2, "end": 20.4, "speed": 0.90, "has_people": False,
                "kicker": "Anatolia Concept",
                "caption": "Elegancia pensada para espacios con carácter.",
            },
        ],
        "endcard": {
            "brand": "ANATOLIA CONCEPT",
            "tagline": "Colección Mármol & Oro",
            "cities": "Cochabamba  ·  Santa Cruz  ·  La Paz",
            "offer_line": "Escríbenos para ver el catálogo completo",
        },
    },
]

renderer = BASE_DIR / "scripts" / "cinema_director_renderer.py"
for st in STORIES:
    sp = STORIES_DIR / f"{st['output_name']}.json"
    sp.write_text(json.dumps(st, ensure_ascii=False, indent=2), encoding="utf-8")
    subprocess.run([sys.executable, str(renderer), "--story", str(sp)], check=True)
