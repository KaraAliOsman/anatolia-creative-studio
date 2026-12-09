#!/usr/bin/env python3
"""
Generates 6 radically distinct, policy-verified JSON remix recipes ready for clip_cutter.py.
Every clip is cross-checked against analysis/catalog.json for duration and strict people policy.
"""

import json
from pathlib import Path

BASE_DIR = Path(r"c:\Users\alios\Downloads\anatolia_video_factory")
CATALOG_PATH = BASE_DIR / "analysis" / "catalog.json"
RECIPES_DIR = BASE_DIR / "recipes"
RECIPES_DIR.mkdir(exist_ok=True)

cat = {x["key"]: x for x in json.loads(CATALOG_PATH.read_text(encoding="utf-8"))}

RECIPES = [
    {
        "output_name": "01_DARK_LUXURY_MARMOL_Y_ORO_9x16",
        "style": "Quiet Luxury Dark Mode — Negro, Mármol y Oro (100% SIN personas, estética editorial nocturna)",
        "clips": [
            {"key": "fb_AnatoliaconceptSC/1574520983582936", "start": 0.3, "end": 3.2, "has_people": False, "note": "Hook macro cinemático Q10 textura petróleo/oro"},
            {"key": "ig_alfombras_turcas/DaeBzg-D5mT", "start": 3.2, "end": 6.4, "has_people": False, "note": "Comedor moderno negro/mármol/dorado"},
            {"key": "ig_casalfombras/DbBUzfLOuPe", "start": 2.5, "end": 4.5, "has_people": False, "note": "Macro relieve vetas doradas"},
            {"key": "ig_alfombras_turcas/Dej8JogisDY", "start": 15.0, "end": 18.2, "has_people": False, "note": "Texturas mármol negro y dorado"},
            {"key": "ig_casalfombras/DTlDLmGAdMj", "start": 8.5, "end": 11.8, "has_people": False, "note": "Exhibición marmolada y petróleo"},
            {"key": "ig_alfombras_turcas/DaeBzg-D5mT", "start": 14.0, "end": 17.5, "has_people": False, "note": "Cierre elegante esquina comedor"},
        ],
    },
    {
        "output_name": "02_ASMR_TEXTURAS_Y_DESENROLLADO_9x16",
        "style": "Sensorial / Tactile ASMR — Ritmo hipnótico de desenrollados, flecos y fibras macro (100% SIN personas)",
        "clips": [
            {"key": "ig_casalfombras/DTLcmhojnqX", "start": 0.5, "end": 3.5, "has_people": False, "note": "Hook desenrollado limpio consecutivo"},
            {"key": "ig_alfombras_turcas/DeaZDe9iooG", "start": 4.5, "end": 7.5, "has_people": False, "note": "Macro relieves y flecos"},
            {"key": "ig_alfombras_turcas/DdJysOwEvSn", "start": 0.2, "end": 3.0, "has_people": False, "note": "Pila con flecos trenzados"},
            {"key": "ig_casalfombras/DSx2BOVAZso", "start": 8.0, "end": 11.0, "has_people": False, "note": "Macro textura suave a rayas"},
            {"key": "ig_alfombras_turcas/DaN0qSgALro", "start": 11.8, "end": 13.8, "has_people": False, "note": "Macro tejido turco detallado"},
            {"key": "ig_casalfombras/DgqlsCEN9w5", "start": 5.0, "end": 8.5, "has_people": False, "note": "Cascada continua de diseños"},
            {"key": "ig_casalfombras/DTLcmhojnqX", "start": 12.0, "end": 15.0, "has_people": False, "note": "Cierre superposición de alfombras"},
        ],
    },
    {
        "output_name": "03_COLOR_Y_ARTESANIA_ANTI_BEIGE_9x16",
        "style": "Editorial Color Manifesto — Rompiendo el beige con Kazak rojo, Persa Tabriz, Kilim terracota y petróleo (100% SIN personas)",
        "clips": [
            {"key": "ig_mundo_de_alfombras/CwyejfUJBNB", "start": 16.5, "end": 19.5, "has_people": False, "note": "Hook explosivo: Kazak rojo carmesí y turquesa"},
            {"key": "ig_casalfombras/DUJAfk-Dv_6", "start": 0.3, "end": 3.2, "has_people": False, "note": "Árbol de la vida, kilim y caucásicas vibrantes"},
            {"key": "ig_mundo_de_alfombras/C2K6kGoJ5Bk", "start": 20.5, "end": 24.0, "has_people": False, "note": "Kilim geométrico salvia, petróleo y terracota"},
            {"key": "ig_mundo_de_alfombras/Cu-oKPFJLq4", "start": 51.0, "end": 54.5, "has_people": False, "note": "Persa Tabriz monumental detalle floral"},
            {"key": "ig_mundo_de_alfombras/Cvx8zUUJaEo", "start": 32.0, "end": 35.0, "has_people": False, "note": "Tribal azul marino y rojo sobre madera"},
            {"key": "fb_AnatoliaconceptSC/1574520983582936", "start": 5.0, "end": 9.0, "has_people": False, "note": "Cierre vintage petróleo/terracota Q10"},
        ],
    },
    {
        "output_name": "04_HOGAR_REAL_BEBE_Y_CALIDEZ_FB_9x16",
        "style": "Human Storytelling Emocional (SOLO FB Personas Permitidas) — Hogar real, bebé jugando, calidez y confort familiar",
        "clips": [
            {"key": "fb_AnatoliaconceptSC/1480658350465544", "start": 2.0, "end": 5.5, "has_people": True, "note": "Hook emocional: bebé gateando sobre alfombra turca"},
            {"key": "fb_AnatoliaconceptSC/1649910816557600", "start": 0.5, "end": 4.0, "has_people": False, "note": "Macro suavidad -> sala cálida"},
            {"key": "fb_AnatoliaconceptSC/1480658350465544", "start": 27.5, "end": 31.5, "has_people": True, "note": "Bebé jugando feliz sobre textura suave"},
            {"key": "ig_anatolia_santacruz/DchOCM2J4vE", "start": 0.2, "end": 5.5, "has_people": True, "note": "Transición creativa lanzando alfombra al dormitorio"},
            {"key": "fb_anatoliabolivia/569306829336455", "start": 1.0, "end": 5.0, "has_people": False, "note": "Living luminoso y acogedor"},
            {"key": "fb_anatoliabolivia/815567013612406", "start": 3.2, "end": 7.0, "has_people": False, "note": "Comedor luminoso con vista al jardín"},
        ],
    },
    {
        "output_name": "05_TRANSICION_DINAMICA_3_AMBIENTES_9x16",
        "style": "Ritmo Rápido Arquitectura & Interiorismo — 1 misma casa transformada: Dormitorio + Sala + Comedor",
        "clips": [
            {"key": "ig_anatolia_santacruz/DchOCM2J4vE", "start": 0.2, "end": 4.5, "has_people": True, "note": "Hook match-cut: lanza alfombra y cae en dormitorio (Anatolia PEOPLE_OK)"},
            {"key": "ig_casalfombras/DSk-E7lgegZ", "start": 0.2, "end": 3.5, "has_people": False, "note": "Dormitorio minimalista madera y crema Q9 (IG clean)"},
            {"key": "ig_mundo_de_alfombras/DAeiowySHhi", "start": 0.4, "end": 3.4, "has_people": False, "note": "Sala contemporánea colección Quadro Q8 (IG clean)"},
            {"key": "ig_alfombras_turcas/C5EGysnumjd", "start": 1.0, "end": 4.2, "has_people": False, "note": "Cortes rápidos ambientes reales Q8 (IG clean)"},
            {"key": "fb_anatoliabolivia/976180827381393", "start": 8.5, "end": 12.5, "has_people": False, "note": "Transición hacia comedor moderno Q8"},
            {"key": "ig_mundo_de_alfombras/DFTtH4ZS5m6", "start": 0.6, "end": 4.0, "has_people": False, "note": "Cierre plano cenital nórdico/botánico Q8 (IG clean)"},
        ],
    },
    {
        "output_name": "06_UNBOXING_SHOWROOM_BOLIVIA_FB_9x16",
        "style": "Documental / Behind-the-Scenes Showroom (SOLO FB Personas Permitidas) — De recién llegada en plástico hasta instalada en casa",
        "clips": [
            {"key": "fb_AnatoliaconceptSC/1418413160340213", "start": 0.5, "end": 4.5, "has_people": True, "note": "Hook unboxing: abriendo plástico de alfombra recién llegada"},
            {"key": "fb_anatoliabolivia/1513225430771064", "start": 16.5, "end": 20.5, "has_people": True, "note": "Presentadora en pasillo central del showroom"},
            {"key": "fb_anatoliaconcept_lp/1539889840409158", "start": 42.0, "end": 46.5, "has_people": True, "note": "Pareja revisando texturas en tienda La Paz"},
            {"key": "fb_AnatoliaconceptSC/1433568901965615", "start": 2.5, "end": 6.5, "has_people": False, "note": "Transición a sala real elegante instalada"},
            {"key": "fb_anatoliabolivia/1496482475608354", "start": 5.3, "end": 9.0, "has_people": False, "note": "Salas modernas minimalistas cierre aspiracional"},
        ],
    },
    {
        "output_name": "07_EDITORIAL_OUTDOOR_PLAYA_Y_PALACIO_9x16",
        "style": "Surreal Outdoor & Editorial Fashion (100% SIN personas) — Playa de piedras, escalinatas palaciegas, parque y revelación en sala",
        "clips": [
            {"key": "tt_anatoliaconcept/7553004981360626952", "start": 0.5, "end": 4.2, "has_people": False, "note": "Hook surreal: alfombra clásica extendida sobre playa de piedras"},
            {"key": "tt_anatoliaconcept/7463957926353374470", "start": 6.2, "end": 9.4, "has_people": False, "note": "Escalinata palaciega con alfombra vintage roja y azul (tramo limpio)"},
            {"key": "tt_anatoliaconcept/7475812223617666310", "start": 2.8, "end": 6.2, "has_people": False, "note": "Alfombra geométrica crema y oro sobre escalinatas de piedra exterior"},
            {"key": "ig_mundo_de_alfombras/CvgJtxOpKUP", "start": 14.8, "end": 17.0, "has_people": False, "note": "Alfombra vintage rosada en parque sobre pasto verde"},
            {"key": "ig_mundo_de_alfombras/CvgJtxOpKUP", "start": 27.5, "end": 30.0, "has_people": False, "note": "Taza de té/café sobre alfombra al aire libre"},
            {"key": "tt_anatoliaconcept_s/7637924755328273684", "start": 1.0, "end": 5.5, "has_people": False, "note": "Cierre en sala moderna luminosa Q=9"},
        ],
    },
    {
        "output_name": "08_MAESTRIA_SEDA_Y_CORTE_A_MEDIDA_9x16",
        "style": "Alta Artesanía & Bespoke Craft (100% SIN personas) — Mandala iridiscente, medallón botánico, corte ovalado a medida y desenrollado cenital",
        "clips": [
            {"key": "tt_anatoliaconcept/7626900505473731861", "start": 0.5, "end": 4.2, "has_people": False, "note": "Hook Q=9: alfombra oscura con medallón botánico y flecos blancos"},
            {"key": "tt_anatoliaconcept/7534483677875572024", "start": 2.0, "end": 5.5, "has_people": False, "note": "Alfombra mandala iridiscente azul, lila y dorado"},
            {"key": "tt_anatoliaconcept/7471333536209980677", "start": 4.0, "end": 7.8, "has_people": False, "note": "Proceso real de corte ovalado a medida y remallado"},
            {"key": "tt_anatoliaconcept/7503672694638955831", "start": 0.5, "end": 4.5, "has_people": False, "note": "Desenrollado cenital limpio de alfombras vintage"},
            {"key": "tt_anatoliaconcept/7713418644394413333", "start": 6.2, "end": 10.2, "has_people": False, "note": "Alfombra negra paisley dorado y plateado Q=9"},
            {"key": "tt_anatoliaconcept_s/7648369095829671189", "start": 5.0, "end": 9.0, "has_people": False, "note": "Detalle limpio de flecos, borde y reverso"},
        ],
    },
    {
        "output_name": "09_HOOK_VIRAL_BOLIVIA_TIKTOK_9x16",
        "style": "TikTok Native Hook + Lifestyle Acogedor (SOLO Bolivia PEOPLE_OK) — Mano rechaza celular/dinero por alfombra + rincón lectura + simulación cenital",
        "clips": [
            {"key": "tt_anatolia_concept_cbba/7662473025308167432", "start": 0.8, "end": 6.5, "has_people": True, "note": "Hook viral: mano rechaza celular/llaves/dinero hasta recibir alfombra"},
            {"key": "tt_anatoliaconcept_s/7655073607361662228", "start": 0.5, "end": 4.5, "has_people": True, "note": "Gancho 'Tú necesitas una alfombra' escrito en los dedos"},
            {"key": "tt_anatolia_concept_cbba/7678438284728519944", "start": 3.5, "end": 8.5, "has_people": False, "note": "Simulación cenital cambiando múltiples diseños en la misma sala"},
            {"key": "tt_anatolia_concept_cbba/7654723983358594311", "start": 10.0, "end": 14.5, "has_people": True, "note": "Rincón acogedor de lectura sobre alfombra turca"},
            {"key": "tt_anatoliaconcept_s/7665460666798509332", "start": 7.5, "end": 11.5, "has_people": False, "note": "Cenital limpio patrón floral rosa viejo y crema Q=9"},
        ],
    },
    {
        "output_name": "10_NAVIDAD_LUXURY_DICIEMBRE_9x16",
        "style": "Campaña Diciembre / Navidad Editorial de Lujo (100% SIN personas, CERO flyer barato) — Árbol de alfombras, rojo/esmeralda, negro y oro",
        "clips": [
            {"key": "tt_anatoliaconcept/7451696004384050438", "start": 1.0, "end": 5.5, "has_people": False, "note": "Hook diciembre: showroom y árbol de Navidad hecho de alfombras"},
            {"key": "tt_anatoliaconcept/7455422131111873798", "start": 0.2, "end": 4.2, "has_people": False, "note": "Interiores maximalistas rojo carmesí y verde esmeralda Q=9"},
            {"key": "tt_anatoliaconcept/7713418644394413333", "start": 2.5, "end": 5.2, "has_people": False, "note": "Alfombra negra con paisley dorado y plateado Q=9"},
            {"key": "ig_alfombras_turcas/DaeBzg-D5mT", "start": 3.2, "end": 6.8, "has_people": False, "note": "Comedor festivo negro, mármol y oro Q=9"},
            {"key": "tt_anatoliaconcept/7441635408716320055", "start": 0.5, "end": 4.0, "has_people": False, "note": "Arte textil en maniquíes sobre fondo oscuro Q=8"},
            {"key": "tt_anatoliaconcept/7451696004384050438", "start": 14.0, "end": 18.0, "has_people": False, "note": "Cierre sala clásica elegante en showroom"},
        ],
    },
]

for r in RECIPES:
    for c in r["clips"]:
        m = cat[c["key"]]
        assert c["end"] <= m["duration"] + 0.5, f"Duration exceeded in {c}"
        if not m["people_allowed"]:
            assert not c["has_people"], f"POLICY VIOLATION in {c}"
    out_path = RECIPES_DIR / f"{r['output_name']}.json"
    out_path.write_text(json.dumps(r, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"VALIDATED & SAVED: {out_path.name} ({len(r['clips'])} clips)")
