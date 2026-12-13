"""
Parallel multimodal video-frame analysis workflow for Anatolia Video Factory.
Reads inventory.json, batches unanalyzed unique contact sheets (8 per agent),
runs fast vision agents in parallel (model="flash"), and saves catalog.json + catalog.csv.
"""

import csv
import json
from pathlib import Path

BASE_DIR = Path(r"c:\Users\alios\Downloads\anatolia_video_factory")
INVENTORY_PATH = BASE_DIR / "inventory.json"
ANALYSIS_DIR = BASE_DIR / "analysis"
PER_VIDEO_DIR = ANALYSIS_DIR / "per_video"
CATALOG_JSON = ANALYSIS_DIR / "catalog.json"
CATALOG_CSV = ANALYSIS_DIR / "catalog.csv"

PER_VIDEO_DIR.mkdir(parents=True, exist_ok=True)

VIDEO_ITEM_SCHEMA = {
    "type": "object",
    "properties": {
        "key": {"type": "string"},
        "has_people_anywhere": {"type": "boolean"},
        "hands_only": {"type": "boolean"},
        "people_frames": {"type": "array", "items": {"type": "integer"}},
        "clean_rug_frames": {"type": "array", "items": {"type": "integer"}},
        "usable_segments": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "start": {"type": "number"},
                    "end": {"type": "number"},
                    "has_people": {"type": "boolean"},
                    "desc": {"type": "string"},
                },
                "required": ["start", "end", "has_people", "desc"],
            },
        },
        "primary_category": {
            "type": "string",
            "enum": [
                "showroom_tour",
                "living_room_reveal",
                "dining_room_reveal",
                "bedroom_reveal",
                "texture_macro",
                "unrolling_action",
                "presenter_pitch",
                "before_after_transform",
                "promo_flyer_motion",
                "lifestyle_walk",
                "craft_detail",
                "comparison_carousel",
            ],
        },
        "rug_styles": {"type": "array", "items": {"type": "string"}},
        "dominant_colors": {"type": "array", "items": {"type": "string"}},
        "camera_motion": {"type": "string"},
        "burned_in_text": {"type": "boolean"},
        "visual_quality": {"type": "integer"},
        "hook_potential": {"type": "integer"},
        "summary_es": {"type": "string"},
        "gancho": {"type": "string"},
        "idea_reutilizar": {"type": "string"},
        "ai_enhance_idea": {"type": "string"},
    },
    "required": [
        "key",
        "has_people_anywhere",
        "hands_only",
        "people_frames",
        "clean_rug_frames",
        "usable_segments",
        "primary_category",
        "rug_styles",
        "dominant_colors",
        "camera_motion",
        "burned_in_text",
        "visual_quality",
        "hook_potential",
        "summary_es",
        "gancho",
        "idea_reutilizar",
        "ai_enhance_idea",
    ],
}

BATCH_SCHEMA = {
    "type": "array",
    "items": VIDEO_ITEM_SCHEMA,
}


def safe_name(key: str) -> str:
    return key.replace("/", "__").replace("\\", "__")


def load_existing() -> dict[str, dict]:
    existing = {}
    for p in PER_VIDEO_DIR.glob("*.json"):
        try:
            d = json.loads(p.read_text(encoding="utf-8"))
            if "key" in d:
                existing[d["key"]] = d
        except Exception:
            pass
    return existing


phase("Load Inventory")
inventory = json.loads(INVENTORY_PATH.read_text(encoding="utf-8"))
inv_by_key = {x["key"]: x for x in inventory}
existing = load_existing()

max_videos = int(args.get("max_videos", 1200))
batch_size = int(args.get("batch_size", 8))
model_name = str(args.get("model", "flash_lite"))

todo = [
    x for x in inventory
    if not x.get("duplicate_of")
    and x["key"] not in existing
    and Path(x["sheet_path"]).exists()
][:max_videos]

log(f"Inventory total={len(inventory)}, already analyzed={len(existing)}, queued for this wave={len(todo)}")

batches = [todo[i:i + batch_size] for i in range(0, len(todo), batch_size)]


def build_prompt(batch_idx: int, items: list[dict]) -> str:
    lines = [
        f"Batch #{batch_idx + 1}: Visual frame analysis of {len(items)} rug/carpet marketing video contact sheets.",
        "",
        "Each contact sheet is a high-density 4x4 grid of 16 timestamped frames (#1 to #16) extracted from a video.",
        "CRITICAL POLICY RULE:",
        "- Accounts tagged [NO_PEOPLE] (ig_casalfombras, ig_alfombras_turcas, ig_mundo_de_alfombras, tt_anatoliaconcept, tt_casalfombras, tt_alfombras_turcas, tt_alfombrasturcas, local_externa_*): People MUST NOT be used! Be EXTRA strict flagging ANY visible person/face/body/customer/seller in `people_frames` and `has_people_anywhere`. Still identify `clean_rug_frames` and `usable_segments` with `has_people: false` for rug-only B-roll spans!",
        "- Accounts tagged [PEOPLE_OK] (fb_anatoliabolivia, fb_AnatoliaconceptSC, fb_anatoliaconcept_lp, ig_anatoliaconcept_*, tt_anatoliaconcept_s, tt_anatolia_concept_cbba, local_bolivia_*): People ARE allowed, still accurately mark `people_frames` and `has_people` per segment so editors know which clips have presenters vs pure B-roll.",
        "",
        "INSTRUCTIONS:",
        "1. Call `read_file` on ALL contact sheet paths below (you can call them in parallel!).",
        "2. Inspect every single frame #1..#16 carefully (check timestamps on the yellow badges, rug styles, colors, text overlays, camera angles, and presence of people).",
        "3. Return ONE JSON array via `finish` containing one entry per video in this batch, matching the exact `key` string.",
        "4. For `usable_segments`, provide 1-3 concrete `[start, end]` second ranges based on consecutive good frames (e.g. if frames #2 3.1s through #5 10.4s are clean rug shots, segment start=2.5, end=10.8, has_people=false). Keep segments >= 1.5s when possible.",
        "5. Write in concise, concrete Spanish (zero clichés):",
        "   - `summary_es`: descripción factual exacta de qué pasa, qué alfombra(s) se ven, luz y encuadre.",
        "   - `gancho`: evaluación de los primeros 2 segundos (si funciona como hook o dónde está el mejor segundo).",
        "   - `idea_reutilizar`: propuesta creativa específica de cómo usar o mezclar este clip en un anuncio profesional de Anatolia Concept.",
        "   - `ai_enhance_idea`: cómo elevar este clip con Higgsfield/Runway si hiciera falta (ej. 'extender plano cenital 3s con cámara dolly', 'limpiar fondo', o 'no requiere IA, plano limpio').",
        "",
        "VIDEOS TO INSPECT:",
    ]
    for it in items:
        pol = "PEOPLE_OK" if it["people_allowed"] else "NO_PEOPLE"
        cap = (it.get("caption") or "").replace("\n", " ")[:140]
        lines.append(
            f"- key: `{it['key']}` | policy: [{pol}] | dur: {it['duration']}s | res: {it['width']}x{it['height']} | sheet: `{it['sheet_path']}` | caption: {cap}"
        )
    return "\n".join(lines)


if batches:
    phase(f"Analyze {len(todo)} Videos ({len(batches)} Parallel Hydrogen Agents, model={model_name})")

    async def run_batch_safe(pair):
        idx, b_items = pair
        try:
            res_list = await agent(
                build_prompt(idx, b_items),
                schema=BATCH_SCHEMA,
                role=f"Hydrogen Vision Batch {idx + 1}",
                model=model_name,
            )
            saved = 0
            for entry in res_list:
                k = entry.get("key")
                if not k:
                    continue
                entry.setdefault("analysis_source", f"hydrogen_{model_name}_16f")
                out_p = PER_VIDEO_DIR / f"{safe_name(k)}.json"
                out_p.write_text(json.dumps(entry, ensure_ascii=False, indent=2), encoding="utf-8")
                existing[k] = entry
                saved += 1
            return saved
        except Exception as e:
            log(f"[WARN] Batch {idx + 1} failed: {e}")
            return 0

    wave_size = int(args.get("wave_size", 12))
    total_saved = 0
    indexed_batches = list(enumerate(batches))
    for w_start in range(0, len(indexed_batches), wave_size):
        wave = indexed_batches[w_start:w_start + wave_size]
        counts = await parallel(wave, run_batch_safe)
        total_saved += sum(counts)
        log(f"Wave {w_start // wave_size + 1}: +{sum(counts)} saved (running total new={total_saved}, overall={len(existing)})")
    log(f"Saved {total_saved} new video analyses (total analyzed: {len(existing)})")
else:
    log("No unanalyzed videos remaining in inventory!")

phase("Build Master Catalog")
catalog = []
for inv in inventory:
    k = inv["key"]
    analysis = existing.get(k)
    if not analysis and inv.get("duplicate_of"):
        # Link duplicate to parent's analysis for completeness
        parent_a = existing.get(inv["duplicate_of"])
        if parent_a:
            analysis = dict(parent_a)
            analysis["key"] = k
            analysis["inherited_from_duplicate"] = inv["duplicate_of"]
    if not analysis:
        continue
    merged = {**inv, **analysis}
    # Compute policy-safe usability flag
    clean_segs = [s for s in (merged.get("usable_segments") or []) if not s.get("has_people")]
    if merged["people_allowed"]:
        merged["policy_status"] = "USABLE_FULL"
    else:
        if not merged.get("has_people_anywhere"):
            merged["policy_status"] = "USABLE_CLEAN_NO_PEOPLE"
        elif clean_segs or (merged.get("clean_rug_frames") and len(merged["clean_rug_frames"]) >= 2):
            merged["policy_status"] = "USABLE_TRIM_ONLY_NO_PEOPLE"
        else:
            merged["policy_status"] = "BLOCKED_HAS_PEOPLE"
    catalog.append(merged)

catalog.sort(key=lambda x: (x.get("duplicate_of") is not None, -(x.get("visual_quality") or 0), -(x.get("hook_potential") or 0)))
CATALOG_JSON.write_text(json.dumps(catalog, ensure_ascii=False, indent=2), encoding="utf-8")

# Write CSV for easy Excel / Sheets inspection
csv_fields = [
    "key", "account", "people_allowed", "policy_status", "duplicate_of",
    "duration", "orientation", "width", "height", "primary_category",
    "visual_quality", "hook_potential", "has_people_anywhere", "hands_only",
    "burned_in_text", "rug_styles", "dominant_colors", "camera_motion",
    "summary_es", "video_path", "sheet_path",
]
with CATALOG_CSV.open("w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=csv_fields)
    w.writeheader()
    for row in catalog:
        out = {k: row.get(k, "") for k in csv_fields}
        out["rug_styles"] = ", ".join(row.get("rug_styles") or [])
        out["dominant_colors"] = ", ".join(row.get("dominant_colors") or [])
        w.writerow(out)

unique_cat = [c for c in catalog if not c.get("duplicate_of")]
from collections import Counter
log(f"Master catalog built: {len(catalog)} total ({len(unique_cat)} unique analyzed)")
log("By policy_status (unique):", dict(Counter(c["policy_status"] for c in unique_cat)))
log("By primary_category (unique):", dict(Counter(c["primary_category"] for c in unique_cat)))
log("By account (unique):", dict(Counter(c["account"] for c in unique_cat)))
