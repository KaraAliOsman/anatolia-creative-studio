#!/usr/bin/env python3
"""
Convierte el analisis Haiku toma-por-toma de la biblioteca importada (library.json)
al formato de analysis/per_video/*.json, para que analyze/organize/clip_cutter lo usen.

  python scripts/merge_biblioteca.py <ruta a library.json>

- No pisa analisis que ya existan en per_video/.
- Usa los timestamps de inventory.json (corre antes extract_frames.py) para calcular
  people_frames y clean_rug_frames a partir de las tomas.
- Guarda campos extra utiles: gancho, que_funciona, idea_reutilizar y la lista de tomas.
"""

import json
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
PER_VIDEO_DIR = BASE_DIR / "analysis" / "per_video"
INVENTORY_PATH = BASE_DIR / "inventory.json"

ACCOUNT_MAP = {
    "fb_anatoliabolivia": "fb_anatoliabolivia", "fb_lp_reels": "fb_anatoliaconcept_lp", "fb_sc_reels": "fb_AnatoliaconceptSC",
    "ig_alfombras_turcas": "ig_alfombras_turcas", "ig_casalfombras": "ig_casalfombras", "ig_mundo_de_alfombras": "ig_mundo_de_alfombras",
    "tt_anatoliaconcept": "tt_anatoliaconcept", "tt_anatoliaconcept_s": "tt_anatoliaconcept_s", "tt_anatolia_concept_cbba": "tt_anatolia_concept_cbba",
}
CATEGORY_MAP = {
    "ambientes_montaje": "living_room_reveal", "reveal_desenrollado": "unrolling_action", "producto_detalle": "texture_macro",
    "promo_oferta": "promo_flyer_motion", "tour_tienda": "showroom_tour", "fotos_slideshow": "comparison_carousel",
    "presentadora_habla": "presenter_pitch", "tutorial_consejo": "presenter_pitch", "humor_sketch": "presenter_pitch",
    "evento_feria": "showroom_tour", "entrega_instalacion": "before_after_transform", "antes_despues": "before_after_transform",
    "tendencia_trend": "lifestyle_walk", "otro": "lifestyle_walk",
}


def as_list(x):
    if isinstance(x, list):
        return x
    if isinstance(x, str) and x.startswith("["):
        try:
            return json.loads(x.replace("'", '"'))
        except Exception:
            pass
    return [s.strip() for s in str(x or "").split(",") if s.strip()]


def convert(v, inv):
    src_acc, vid = v["key"].split("__", 1)
    key = f"{ACCOUNT_MAP[src_acc]}/{vid}"
    tomas = v.get("tomas") or []
    people = lambda t: (t.get("personas") or "ninguna") != "ninguna"
    ts = (inv.get(key) or {}).get("timestamps") or []

    def frames(pred):
        out = []
        for i, t in enumerate(ts, start=1):
            for tm in tomas:
                if float(tm["start"]) <= t < float(tm["end"]) and pred(tm):
                    out.append(i)
                    break
        return out

    segs = sorted((t for t in tomas if (t.get("limpia_reutilizable") or int(t.get("calidad") or 0) >= 3)
                   and float(t["end"]) - float(t["start"]) >= 1.0),
                  key=lambda t: (-int(t.get("calidad") or 0), float(t["start"])))[:8]
    with_text = sum(1 for t in tomas if t.get("texto_encima"))
    people_tomas = [t for t in tomas if people(t)]
    return key, {
        "key": key,
        "has_people_anywhere": (v.get("personas") or "ninguna") != "ninguna" or bool(people_tomas),
        "hands_only": bool(people_tomas) and all("mano" in str(t.get("personas")) for t in people_tomas),
        "people_frames": frames(people),
        "clean_rug_frames": frames(lambda t: t.get("limpia_reutilizable") and not people(t)),
        "usable_segments": [{"start": float(t["start"]), "end": float(t["end"]), "has_people": people(t),
                             "desc": t.get("desc", "")} for t in sorted(segs, key=lambda t: float(t["start"]))],
        "primary_category": CATEGORY_MAP.get(v.get("formato"), "lifestyle_walk"),
        "rug_styles": as_list(v.get("estilos_alfombra")),
        "dominant_colors": [],
        "camera_motion": str(v.get("estilo_edicion") or "")[:200],
        "burned_in_text": bool(tomas) and with_text / len(tomas) > 0.3,
        "visual_quality": min(10, 2 * int(v.get("calidad_general") or 0)),
        "hook_potential": min(10, 2 * int(v.get("potencial") or 0)),
        "summary_es": v.get("resumen", ""),
        "gancho": v.get("gancho", ""),
        "que_funciona": v.get("que_funciona", ""),
        "idea_reutilizar": v.get("idea_reutilizar", ""),
        "formato_biblioteca": v.get("formato", ""),
        "tomas": tomas,
        "analysis_source": "biblioteca_haiku_tomas",
    }


def main():
    lib = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    inv = {x["key"]: x for x in json.loads(INVENTORY_PATH.read_text(encoding="utf-8"))}
    PER_VIDEO_DIR.mkdir(parents=True, exist_ok=True)
    new = skipped = missing = 0
    for v in lib:
        key, entry = convert(v, inv)
        if key not in inv:
            missing += 1
            continue
        out = PER_VIDEO_DIR / f"{key.replace('/', '__')}.json"
        if out.exists():
            skipped += 1
            continue
        out.write_text(json.dumps(entry, ensure_ascii=False, indent=2), encoding="utf-8")
        new += 1
    print(f"nuevos={new} ya_existian={skipped} sin_video_en_inventario={missing}")


if __name__ == "__main__":
    main()
