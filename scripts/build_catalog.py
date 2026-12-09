#!/usr/bin/env python3
"""
Reconstruye analysis/catalog.json y catalog.csv desde inventory.json + analysis/per_video/*.json.
Es la fase "Build Master Catalog" de analyze_workflow.py, separada para poder correrla sola
(despues de extract_frames.py, merge_biblioteca.py o cualquier analisis nuevo).

  python scripts/build_catalog.py [--import-results <workflow_output.json>]

--import-results: guarda primero en per_video/ los analisis devueltos por un workflow
(lista JSON de entradas con "key"), sin pisar los que ya existen.
"""

import argparse
import collections
import csv
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
INVENTORY_PATH = BASE_DIR / "inventory.json"
ANALYSIS_DIR = BASE_DIR / "analysis"
PER_VIDEO_DIR = ANALYSIS_DIR / "per_video"
CATALOG_JSON = ANALYSIS_DIR / "catalog.json"
CATALOG_CSV = ANALYSIS_DIR / "catalog.csv"

CSV_FIELDS = [
    "key", "account", "people_allowed", "policy_status", "duplicate_of",
    "duration", "orientation", "width", "height", "primary_category",
    "visual_quality", "hook_potential", "has_people_anywhere", "hands_only",
    "burned_in_text", "rug_styles", "dominant_colors", "camera_motion",
    "summary_es", "analysis_source", "video_path", "sheet_path",
]


def safe_name(key):
    return key.replace("/", "__").replace("\\", "__")


def import_results(path, inv_keys):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    saved = 0
    for e in data:
        k = e.get("key")
        if not k or k not in inv_keys:
            continue
        out = PER_VIDEO_DIR / f"{safe_name(k)}.json"
        if out.exists():
            continue
        e.setdefault("analysis_source", "haiku_contact_sheet")
        out.write_text(json.dumps(e, ensure_ascii=False, indent=2), encoding="utf-8")
        saved += 1
    print(f"importados {saved} analisis nuevos de {len(data)}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--import-results")
    args = ap.parse_args()

    inventory = json.loads(INVENTORY_PATH.read_text(encoding="utf-8"))
    PER_VIDEO_DIR.mkdir(parents=True, exist_ok=True)
    if args.import_results:
        import_results(args.import_results, {x["key"] for x in inventory})

    existing = {}
    for p in PER_VIDEO_DIR.glob("*.json"):
        try:
            d = json.loads(p.read_text(encoding="utf-8"))
            if "key" in d:
                existing[d["key"]] = d
        except Exception:
            pass

    catalog = []
    for inv in inventory:
        k = inv["key"]
        analysis = existing.get(k)
        if not analysis and inv.get("duplicate_of"):
            parent = existing.get(inv["duplicate_of"])
            if parent:
                analysis = dict(parent)
                analysis["key"] = k
                analysis["inherited_from_duplicate"] = inv["duplicate_of"]
        if not analysis:
            continue
        merged = {**inv, **analysis}
        clean_segs = [s for s in (merged.get("usable_segments") or []) if not s.get("has_people")]
        if merged["people_allowed"]:
            merged["policy_status"] = "USABLE_FULL"
        elif not merged.get("has_people_anywhere"):
            merged["policy_status"] = "USABLE_CLEAN_NO_PEOPLE"
        elif clean_segs or len(merged.get("clean_rug_frames") or []) >= 2:
            merged["policy_status"] = "USABLE_TRIM_ONLY_NO_PEOPLE"
        else:
            merged["policy_status"] = "BLOCKED_HAS_PEOPLE"
        catalog.append(merged)

    catalog.sort(key=lambda x: (x.get("duplicate_of") is not None, -(x.get("visual_quality") or 0), -(x.get("hook_potential") or 0)))
    CATALOG_JSON.write_text(json.dumps(catalog, ensure_ascii=False, indent=2), encoding="utf-8")
    with CATALOG_CSV.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=CSV_FIELDS)
        w.writeheader()
        for row in catalog:
            out = {k: row.get(k, "") for k in CSV_FIELDS}
            out["rug_styles"] = ", ".join(row.get("rug_styles") or [])
            out["dominant_colors"] = ", ".join(row.get("dominant_colors") or [])
            w.writerow(out)

    unique = [c for c in catalog if not c.get("duplicate_of")]
    missing = [x["key"] for x in inventory if not x.get("duplicate_of") and x["key"] not in existing]
    print(f"catalogo: {len(catalog)} total, {len(unique)} unicos analizados, {len(missing)} unicos sin analisis")
    print("por politica:", dict(collections.Counter(c["policy_status"] for c in unique)))
    print("por cuenta:", dict(collections.Counter(c["account"] for c in unique)))


if __name__ == "__main__":
    main()
