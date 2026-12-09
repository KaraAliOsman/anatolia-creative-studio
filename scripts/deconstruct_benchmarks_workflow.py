"""
Incremental Parallel Director-Level Teardown Workflow for all 48 Global Benchmark Reels.
Skips the 18 already-deconstructed Reels and runs 5 parallel Director vision agents
on the 30 NEW 16-frame (4x4) global benchmark Reels, merging into benchmark_teardowns.json
and regenerating references/ad_blueprints_teardown.md.
"""

import json
from pathlib import Path

BASE_DIR = Path(r"c:\Users\alios\Downloads\anatolia_video_factory\brand_references")
INV_PATH = BASE_DIR / "benchmark_reels_inventory.json"
OUT_PATH = BASE_DIR / "benchmark_teardowns.json"
MD_OUT = Path(r"c:\Users\alios\Downloads\anatolia_video_factory\agent_skill\anatolia-creative-director\references\ad_blueprints_teardown.md")

TEARDOWN_SCHEMA = {
    "type": "array",
    "items": {
        "type": "object",
        "properties": {
            "key": {"type": "string"},
            "brand": {"type": "string"},
            "ad_archetype": {"type": "string"},
            "camera_opening_0_2s": {"type": "string"},
            "camera_movements": {"type": "array", "items": {"type": "string"}},
            "transitions_detected": {"type": "array", "items": {"type": "string"}},
            "lighting_and_color_grade": {"type": "string"},
            "dominant_palette_hex_desc": {"type": "string"},
            "text_and_offer_design": {"type": "string"},
            "pacing_strategy": {"type": "string"},
            "why_it_works": {"type": "string"},
            "anatolia_adaptation_recipe": {"type": "string"},
        },
        "required": [
            "key", "brand", "ad_archetype", "camera_opening_0_2s",
            "camera_movements", "transitions_detected", "lighting_and_color_grade",
            "dominant_palette_hex_desc", "text_and_offer_design", "pacing_strategy",
            "why_it_works", "anatolia_adaptation_recipe",
        ],
    },
}

phase("Load 48 Benchmark Reels")
items = json.loads(INV_PATH.read_text(encoding="utf-8"))
existing_list = json.loads(OUT_PATH.read_text(encoding="utf-8")) if OUT_PATH.exists() else []
existing = {x["key"]: x for x in existing_list}

todo = [x for x in items if x["key"] not in existing and Path(x["sheet_path"]).exists()]
batches = [todo[i:i + 6] for i in range(0, len(todo), 6)]
log(f"Total benchmark reels={len(items)}, already analyzed={len(existing)}, queued NEW={len(todo)} ({len(batches)} agents)")


def make_prompt(idx: int, batch: list[dict]) -> str:
    lines = [
        f"Director Teardown Batch #{idx + 1}: Analyze these {len(batch)} NEW global luxury/rug/design benchmark Reels.",
        "Each contact sheet is a high-density 4x4 grid (16 timestamped frames) with measured FFmpeg shot counts.",
        "Call `read_file` on ALL contact sheets below (in parallel), inspect all 16 frames closely, and return the JSON array via `finish` in crisp Spanish.",
        "Focus on concrete, non-generic director details (exact 0-2s opening, lens/angle, real transitions, lighting mood, text/offer layout, and how Anatolia Concept adapts it without AI slop).",
        "",
        "NEW BENCHMARK REELS:",
    ]
    for it in batch:
        lines.append(
            f"- key: `{it['key']}` | brand: {it['brand']} | dur: {it['duration']}s | shots: {it['num_shots']} ({it['avg_shot_sec']}s/cut) | note: {it['note']} | sheet: `{it['sheet_path']}`"
        )
    return "\n".join(lines)


if batches:
    phase(f"Deconstruct {len(todo)} New Global Reels")
    res_batches = await parallel(
        list(enumerate(batches)),
        lambda pair: agent(
            make_prompt(pair[0], pair[1]),
            schema=TEARDOWN_SCHEMA,
            role=f"Director Analyst New {pair[0] + 1}",
            model="flash",
        ),
    )
    for b in res_batches:
        for entry in b:
            existing[entry["key"]] = entry

by_key = {x["key"]: x for x in items}
merged = []
for it in items:
    k = it["key"]
    if k in existing:
        merged.append({**it, **existing[k], "sheet_path": it["sheet_path"]})

OUT_PATH.write_text(json.dumps(merged, ensure_ascii=False, indent=2), encoding="utf-8")

# Rebuild markdown bible with all 48 teardowns
md = [
    f"# Despiece Cinematográfico de {len(merged)} Reels Mundiales (16 Fotogramas 4x4)",
    "",
    "Referencia visual y estructural de élite para agentes Opus 5.5 cubriendo **Nordic Knots, Ruggable, cc-tapis, Jaipur Rugs, Nanimarquina, Zara Home, Jacquemus, Loewe, Cold Picnic, Studio McGee, Bang & Olufsen, Architectural Digest y Aesop**.",
    "",
]
for i, t in enumerate(merged, 1):
    md.extend([
        f"## {i:02d}. {t['brand'].upper()} — {t['ad_archetype']} (`{t['key']}`)",
        f"- **Link:** {t['url']} | **Métrica:** `{t['duration']}s` · `{t['num_shots']}` planos (`{t['avg_shot_sec']}s/corte`)",
        f"- **Apertura 0–2s:** {t['camera_opening_0_2s']}",
        f"- **Cámara:** {', '.join(t.get('camera_movements') or [])}",
        f"- **Transiciones:** {', '.join(t.get('transitions_detected') or [])}",
        f"- **Luz & Color:** {t['lighting_and_color_grade']}",
        f"- **Texto / Oferta:** {t['text_and_offer_design']}",
        f"- **Por qué funciona:** {t['why_it_works']}",
        f"- **Adaptación Anatolia:** {t['anatolia_adaptation_recipe']}",
        "",
    ])
MD_OUT.write_text("\n".join(md), encoding="utf-8")
log(f"TOTAL GLOBAL BENCHMARK TEARDOWNS SAVED: {len(merged)} -> {OUT_PATH}")
