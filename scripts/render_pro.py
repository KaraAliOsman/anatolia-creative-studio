#!/usr/bin/env python3
"""
Render PRO para las recetas de Anatolia Video Factory.

A diferencia de clip_cutter.py (une clips mudos), esto produce el anuncio terminado:
  - musica (Age of Emotions por defecto) con los cortes pegados al ritmo
  - textos animados (gancho, captions, etiquetas, 50% OFF en Navidad...)
  - cierre de marca con logo, ciudad y direccion de la tienda

Lee tus recipes/*.json tal cual. Los textos/musica de cada receta viven aparte en
recipes/pro_textos.json (asi generate_recipes.py puede regenerar recetas sin pisarlos).

Uso:
  python scripts/render_pro.py recipes/03_COLOR_Y_ARTESANIA_ANTI_BEIGE_9x16.json --store cbba
  python scripts/render_pro.py recipes/*.json --store all          # 4 tiendas
  python scripts/render_pro.py recipes/01_*.json --store lp --snap   # solo fotogramas de control

Tiendas: cbba, lp, sc, cl. Salida: renders/pro/<tienda>/<receta>.mp4
"""

import argparse
import glob
import json
import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
ENGINE = BASE_DIR / "engine" / "engine.py"
CATALOG_PATH = BASE_DIR / "analysis" / "catalog.json"
INVENTORY_PATH = BASE_DIR / "inventory.json"
PER_VIDEO_DIR = BASE_DIR / "analysis" / "per_video"
TEXTOS_PATH = BASE_DIR / "recipes" / "pro_textos.json"
SPECS_DIR = BASE_DIR / "engine" / "specs"
STORES = ["cbba", "lp", "sc", "cl"]
DEFAULT_MUSIC = {"id": "orhan_age_of_emotions", "entry": 159.705, "hit_at": 0.4}


def load_index():
    idx = {}
    if INVENTORY_PATH.exists():
        for it in json.loads(INVENTORY_PATH.read_text(encoding="utf-8")):
            idx[it["key"]] = dict(it)
    if CATALOG_PATH.exists():
        for it in json.loads(CATALOG_PATH.read_text(encoding="utf-8")):
            idx.setdefault(it["key"], {}).update(it)
    for p in PER_VIDEO_DIR.glob("*.json"):
        try:
            d = json.loads(p.read_text(encoding="utf-8"))
            if d.get("key") in idx:
                idx[d["key"]].update(d)
        except Exception:
            pass
    return idx


def policy_check(clip, meta):
    """Mismo bloqueo que clip_cutter.py, mas: en cuentas SIN personas, ningun fotograma
    marcado con personas puede caer dentro del tramo elegido."""
    if meta.get("people_allowed", False):
        return
    key = clip["key"]
    if clip.get("has_people"):
        raise SystemExit(f"POLITICA: {key} es de una cuenta SIN personas y el clip esta marcado con personas")
    ts = meta.get("timestamps") or []
    a, b = float(clip["start"]), float(clip["end"])
    for i in meta.get("people_frames") or []:
        if 1 <= i <= len(ts) and a - 0.3 <= ts[i - 1] <= b + 0.3:
            raise SystemExit(f"POLITICA: {key} tiene personas en {ts[i - 1]}s, dentro del tramo {a}-{b}s")


def recipe_to_spec(recipe, store, extra, idx):
    shots = []
    for i, c in enumerate(recipe["clips"]):
        meta = idx.get(c["key"])
        if not meta:
            raise SystemExit(f"No esta en el catalogo/inventario: {c['key']}")
        policy_check(c, meta)
        src = Path(meta["video_path"])
        if not src.is_absolute():
            src = BASE_DIR / src
        rel = src.resolve().relative_to(BASE_DIR.resolve()).as_posix()
        dur = (float(c["end"]) - float(c["start"])) / float(c.get("speed", 1.0) or 1.0)
        shots.append({"src": rel, "in": float(c["start"]), "out": float(c["end"]), "dur": round(dur, 3),
                      "trans": c.get("trans", extra.get("trans", "cut") if i else "cut"), "crop": c.get("crop")})
    endcard = dict(extra.get("endcard") or {"title": "Alfombras turcas"})
    endcard.setdefault("dur", 4.0)
    return {
        "id": recipe.get("output_name", "receta"),
        "store": store,
        "music": extra.get("music") or DEFAULT_MUSIC,
        "base_dim": extra.get("base_dim", 0.18),
        "shots": shots,
        "texts": extra.get("texts", []),
        "endcard": endcard,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("recipes", nargs="+")
    ap.add_argument("--store", default="cbba", help="cbba | lp | sc | cl | all")
    ap.add_argument("--snap", action="store_true", help="solo fotogramas de control, sin render")
    args = ap.parse_args()

    files = [Path(f) for pat in args.recipes for f in (glob.glob(pat) or [pat])]
    stores = STORES if args.store == "all" else [args.store]
    textos = json.loads(TEXTOS_PATH.read_text(encoding="utf-8")) if TEXTOS_PATH.exists() else {}
    idx = load_index()
    SPECS_DIR.mkdir(parents=True, exist_ok=True)
    fails = 0
    for f in files:
        recipe = json.loads(f.read_text(encoding="utf-8"))
        extra = textos.get(recipe.get("output_name", f.stem), {})
        for st in stores:
            spec = recipe_to_spec(recipe, st, extra, idx)
            spec["id"] = f"{spec['id']}__{st}"
            sp = SPECS_DIR / f"{spec['id']}.json"
            sp.write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf-8")
            print(f"=== {spec['id']} ===", flush=True)
            r = subprocess.run([sys.executable, "-I", str(ENGINE), "snap" if args.snap else "render", str(sp)], cwd=str(ENGINE.parent))
            fails += r.returncode != 0
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
