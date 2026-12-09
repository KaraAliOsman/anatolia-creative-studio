#!/usr/bin/env python3
"""
Upgrades the Anatolia Creative Director Skill and interactive Reference Board with:
  - Full shot-by-shot teardown of 18 global benchmark Reels (camera openings, transitions, pacing, lighting, text)
  - 6 executable FFmpeg color grading recipes + 8 curated color combinations
  - Complete Sound Design, Music & Foley Bible + playable HTML5 SFX library (8 .wav files)
  - Updated SKILL.md pointing agents to every single asset and pro_renderer.py
"""

import json
from pathlib import Path

BASE_DIR = Path(r"c:\Users\alios\Downloads\anatolia_video_factory")
REF_DIR = BASE_DIR / "brand_references"
FONTS_DIR = REF_DIR / "fonts"
SFX_DIR = REF_DIR / "sfx"
SKILL_DIR = BASE_DIR / "agent_skill" / "anatolia-creative-director"
SKILL_REF = SKILL_DIR / "references"
SKILL_REF.mkdir(parents=True, exist_ok=True)

dna = json.loads((REF_DIR / "brand_dna_master.json").read_text(encoding="utf-8"))
teardowns = json.loads((REF_DIR / "benchmark_teardowns.json").read_text(encoding="utf-8"))
presets = json.loads((REF_DIR / "presets" / "color_grades.json").read_text(encoding="utf-8"))

# 1) ad_blueprints_teardown.md (All 18 Global Benchmark Reels)
td_lines = [
    "# Despiece Cinematográfico de 18 Reels Mundiales (Referencia Real Para Agentes)",
    "",
    "Cada Reel fue descargado, medido con `ffmpeg scdet` (cortes exactos y segundos promedio por plano) y deconstruido fotograma a fotograma (hojas 4x3 = 12 frames).",
    "",
]
for i, t in enumerate(teardowns, 1):
    td_lines.extend([
        f"## {i:02d}. {t['brand'].upper()} — {t['ad_archetype']} (`{t['key']}`)",
        f"- **Link original:** {t['url']}",
        f"- **Métrica real medida:** `{t['duration']}s` totales | `{t['num_shots']}` planos | promedio **`{t['avg_shot_sec']}s / plano`**",
        f"- **Apertura de cámara (0–2s):** {t['camera_opening_0_2s']}",
        f"- **Movimientos de cámara:** {', '.join(t.get('camera_movements') or [])}",
        f"- **Transiciones detectadas:** {', '.join(t.get('transitions_detected') or [])}",
        f"- **Iluminación y color grading:** {t['lighting_and_color_grade']}",
        f"- **Paleta visual:** {t['dominant_palette_hex_desc']}",
        f"- **Diseño de texto / ofertas:** {t['text_and_offer_design']}",
        f"- **Estrategia de ritmo:** {t['pacing_strategy']}",
        f"- **Por qué engancha:** {t['why_it_works']}",
        f"- **Cómo adaptarlo a Anatolia Concept:** {t['anatolia_adaptation_recipe']}",
        "",
    ])
(SKILL_REF / "ad_blueprints_teardown.md").write_text("\n".join(td_lines), encoding="utf-8")

# 2) camera_openings_and_transitions.md
cam_md = """# Biblia de Aperturas de Cámara (0–2s), Transiciones y Ritmo de Edición

Basado en la medición empírica de 18 Reels top de **Nordic Knots, Ruggable, cc-tapis, Jaipur Rugs, Nanimarquina, Zara Home, Jacquemus y Loewe**.

---

## 1. Las 12 Aperturas de Cámara (0–2s) que Detienen el Scroll

| # | Apertura de Cámara (0–2s) | Referencia | Efecto Psicológico | Cuándo usarla en Anatolia |
| :-: | :--- | :--- | :--- | :--- |
| **A1** | **Macro extremo en movimiento lento sobre fibras/relieve** | Loewe / Ruggable | Activa el deseo táctil ("quiero tocarlo") | ASMR, Seda Turca, Dark Luxury |
| **A2** | **Plano cenital (90° desde arriba) de desenrollado o patrón** | Jaipur Rugs / Nanimarquina | Geometría hipnótica y simetría inmediata | Desenrollado vintage, nórdico, mandala |
| **A3** | **Contraste Outdoor Surreal** *(alfombra en playa, palacio, pasto)* | Jacquemus / Jaipur Rugs | *Pattern interrupt* total en 0.5s | Reels virales de alcance masivo |
| **A4** | **Objeto en movimiento / Acción física en el frame 1** *(lanzar rollo, cortar plástico)* | Ruggable / Anatolia SC | El cerebro espera ver el desenlace | Match-Cut a dormitorio, Unboxing showroom |
| **A5** | **Plano detalle arquitectónico -> Reveal amplio** *(borde/esquina hacia sala)* | Nordic Knots / Zara Home | Construye expectativa y sensación de espacio | Salas luminosas, comedores Q=8–9 |
| **A6** | **Plano fijo seguro de 1 sola toma (One-Take Confidence)** | Nordic Knots / Jaipur | Comunica lujo real; no necesita trucos baratos | Salas de altísimo nivel, luz de velas/tarde |
| **A7** | **Piso vacío desnudo (0–1.5s) -> Golpe al beat -> Sala vestida** | Ruggable | Prueba visual irrefutable del valor del producto | Anuncios de conversión directa (Meta Ads) |
| **A8** | **Micro-gancho humano de 1.5s** *(gesto de mano, rechazo de objetos, humor seco)* | Jacquemus / Loewe | Retención nativa de TikTok sin parecer anuncio | Solo cuentas Bolivia (`PEOPLE_OK`) |
| **A9** | **Plano crudo documental de oficio/origen** *(lavado, corte ovalado, telar)* | cc-tapis / Jaipur Rugs | Autoridad artesanal instantánea | Justificar ticket medio/alto sin descuentos |
| **A10** | **Cambio de luz en tiempo real** *(luz blanca vs luz cálida sobre misma pieza)* | Ruggable / Educativo | Curiosidad técnica + altísimos guardados | Reels educativos para compradores indecisos |
| **A11** | **Tarjeta de bloque de color mate + capítulo** *(0.8s antes del primer plano)* | Nanimarquina | Estética galería europea, ordena el feed | Colecciones nuevas y Anti-Beige |
| **A12** | **Encuadre rasante al nivel del piso (Low-Angle Floor Glide)** | Bang & Olufsen / Zara | Hace que la alfombra se vea monumental y densa | Dormitorios, pasilleras, comedores mármol |

---

## 2. Reglas Empíricas de Ritmo (Segundos por Plano Medidos con FFmpeg)

- **Bucle Hipnótico Ultra-Corto (4–8s totales | `1.2–1.6s/plano`):** Estilo *Loewe* y *Jaipur SALE*. Ideal para remarketing, portadas de oferta limpia y loops que la gente ve 3 veces sin darse cuenta.
- **Performance / Viral Dinámico (15–28s totales | `1.6–2.3s/plano`):** Estilo *Ruggable*, *Jacquemus* y *cc-tapis* viral. Cambia de ángulo o distancia (General -> Medio -> Macro) en CADA corte para no aburrir.
- **Editorial de Temporada / Tour (25–45s totales | `2.6–4.0s/plano`):** Estilo *Zara Home* y *Nordic Knots Home Tour*. Permite respirar la arquitectura y leer subtítulos calmados.
- **Lujo Silencioso / Contemplativo (10–20s totales | `6.0–18.0s/plano` o One-Take):** Estilo *Nordic Knots* y *Jaipur Candlelit*. Prohibido apurar; solo usar con clips Q=9–10 de iluminación impecable.

---

## 3. Las 8 Transiciones Aprobadas (y las PROHIBIDAS)

**APROBADAS:**
1. **Corte seco al beat (`cut`)**: Regla de oro en lujo moderno y Anti-Beige (alterna siempre plano abierto <-> plano macro).
2. **Corte en movimiento (`cut on action`)**: Cortar exactamente a mitad de un desenrollado, paso o giro de cámara.
3. **Disolvencia suave (`dissolve`, `0.30–0.45s`)**: Exclusiva para *Zara Home*, *Nordic Knots* y *Dark Luxury* (sensación sedosa).
4. **Match-Cut espacial**: Rollo lanzado en tienda -> cae extendido en dormitorio (`ig_anatolia_santacruz/DchOCM2J4vE`).
5. **Fade a negro editorial (`fadeblack`, `0.35s`)**: Entre actos de un mini-documental (taller -> sala terminada).
6. **Bloque de color capítulo (`0.7s`)**: Tarjeta sólida mate (`#8E0000` o `#0D613E`) estilo *Nanimarquina* entre colecciones.
7. **Barrido lateral limpio (`smoothleft`, `0.25s`)**: Para comparativas "Opción A vs Opción B vs Opción C".
8. **Corte por obstrucción (Whip/Mask pass)**: Pasar detrás de una mesa, silla o rollo para cambiar de ambiente.

**PROHIBIDAS (Matan el estatus de marca):**
- Transiciones 3D giratorias de CapCut, corazones, estrellas, zoom glitch agresivo, destellos neón tipo discoteca o texto rebotando sin control.
"""
(SKILL_REF / "camera_openings_and_transitions.md").write_text(cam_md, encoding="utf-8")

# 3) sound_and_music_bible.md
sfx_list = sorted(p.name for p in SFX_DIR.glob("*.wav"))
sound_md = f"""# Biblia de Sonido, Música, Foley ASMR y Voz en Off

Ubicación del pack SFX listo para FFmpeg (royalty-free, 48kHz estéreo):
`c:\\Users\\alios\\Downloads\\anatolia_video_factory\\brand_references\\sfx\\`

## 1. Tu Pack de 8 SFX de Estudio Listos Para Usar

| Archivo `.wav` | Uso Exacto | Volumen Mezcla |
| :--- | :--- | :---: |
| `sub_drop_obsidian.wav` | Golpe grave cinematográfico en el segundo `0.15s` al aparecer el titular (`SALE`, `ESENCIA`, `SEDA TURCA`). | `0.70–0.80` |
| `whoosh_soft_luxury.wav` | Transición sedosa en disolvencias (`dissolve`) para Zara Home, Nordic Knots y Dark Luxury. | `0.35–0.45` |
| `whoosh_fast_whip.wav` | Transición rápida para Match-Cuts, comparativas A/B/C y ritmos de 120 BPM. | `0.40–0.50` |
| `fabric_unroll_swell.wav` | Sonido orgánico de tela gruesa/lana desplegándose (potencia clips mudos de desenrollado). | `0.45–0.55` |
| `text_pop_clean.wav` | Micro-clic orgánico de madera/fieltro al aparecer una etiqueta de precio o dato técnico (`100% Algodón`). | `0.30–0.40` |
| `riser_warm_swell.wav` | Subida cálida de 1.9s justo antes del corte **Antes -> Después** (piso vacío -> sala terminada). | `0.35–0.45` |
| `shimmer_gold_chime.wav` | Brillo armónico sutil al cerrar el video con el logo `ANATOLIA CONCEPT`. | `0.45–0.55` |
| `camera_shutter_soft.wav` | Clic analógico suave para diarios visuales tipo Jacquemus / Zara Home. | `0.40–0.45` |

## 2. Dirección Musical y de Voz por Estilo

| Estilo Visual | Música (BPM y Género) | Foley / SFX | Voz en Off |
| :--- | :--- | :--- | :--- |
| **Dark Luxury (RH / Nordic Knots / B&O)** | 70–85 BPM · Cello minimalista, piano profundo, *deep ambient* | `sub_drop_obsidian` + `whoosh_soft_luxury` + `shimmer_gold_chime` | Opcional: voz grave, pausada, 3 frases máx. |
| **Sensorial ASMR (Beni / Loewe)** | Sin música o drone ambiental ultra-bajo (`-24 LUFS`) | `fabric_unroll_swell` + audio original real de roce/desenrollado | **CERO voz** (dejar respirar la textura). |
| **Anti-Beige & Artesanía (cc-tapis / Jaipur)** | 95–108 BPM · *Modern Oud / Anatolian downtempo electronic* | `sub_drop_obsidian` + cortes secos al bombo | Narración tipo documental breve con subtítulos `#F2CA56`. |
| **Conversión Performance (Ruggable)** | 112–122 BPM · *Warm indie groove / upbeat acoustic* | `riser_warm_swell` (Antes->Después) + `text_pop_clean` | Voz cercana, enérgica, hook en 1.5s, 0 rodeos. |
| **Editorial Temporada / Navidad (Zara Home)** | 80–95 BPM · Jazz acústico íntimo, cuerdas suaves, piano cálido | `camera_shutter_soft` + `whoosh_soft_luxury` | Sin voz (solo títulos `[ Historia 01 ]`) o voz susurrada. |
| **Humor & Trends Bolivia (Jacquemus / TikTok)** | Audio tendencia limpio o silencio cómico de 1.5s -> entrada de beat | `text_pop_clean` + `whoosh_fast_whip` | Audio natural real en tienda (solo cuentas Bolivia). |

## 3. Regla de Oro de Niveles de Audio
- **Voz en off:** `-14` a `-12 LUFS` (siempre protagonista y nítida).
- **Música cuando hay voz:** bajar a `-24` a `-26 LUFS` (ducking real de -12 dB).
- **Música sin voz:** `-14 LUFS` con `alimiter=limit=0.95` para que no distorsione en celulares.
- **Regla del silencio estratégico:** 0.3s de silencio total justo antes del golpe del *Después* multiplica el impacto del reveal.
"""
(SKILL_REF / "sound_and_music_bible.md").write_text(sound_md, encoding="utf-8")

# 4) color_and_grading_palettes.md
col_lines = [
    "# Combinaciones de Color y Perfiles de Color Grading Ejecutables (FFmpeg)",
    "",
    "Todos los filtros están guardados en `brand_references/presets/color_grades.json` y se aplican automáticamente con `pro_renderer.py --grade <nombre>`.",
    "",
    "## 1. Los 6 Perfiles de Color Grading de Video",
    "",
]
for k, g in presets["color_grades"].items():
    col_lines.extend([
        f"### `{k}` *(Referencia: {g['brand_ref']})*",
        f"- **Look:** {g['mood']}",
        f"- **Filtro FFmpeg exacto:** `{g['ffmpeg_vf']}`",
        f"- **Paleta asociada:** `{json.dumps(g['palette'])}`",
        "",
    ])
col_lines.extend([
    "## 2. Las 8 Combinaciones de Color Para Anuncios, Portadas y Gráficos",
    "",
    "| Combo | Referencia | Fondo | Tarjeta | Texto | Acento | Cuándo usar |",
    "| :--- | :--- | :---: | :---: | :---: | :---: | :--- |",
])
for c in presets["color_combinations_for_ads"]:
    col_lines.append(
        f"| **{c['name']}** | {c['ref']} | `{c['bg']}` | `{c['card']}` | `{c['text']}` | `{c['accent']}` | {c['use']} |"
    )
(SKILL_REF / "color_and_grading_palettes.md").write_text("\n".join(col_lines), encoding="utf-8")

# 5) Update SKILL.md so every future agent sees the expanded production bible & pro_renderer.py!
SKILL_MD = """---
name: anatolia-creative-director
description: Complete Production-Grade Creative Direction, Cinematography, Color Grading, Sound Design, Offer Typography, and Automated Rendering Skill for Anatolia Concept (Bolivia). Load this skill whenever designing ads, scripting Reels/TikToks, editing/mixing videos, designing offer graphics, or planning campaigns for Anatolia Concept. Guarantees zero repetitive styles, strict people/no-people compliance, and world-class luxury rug & home-design execution.
---

# Anatolia Concept — Master Creative Director & Production Skill

## Non-Negotiable Production Rules

1. **ANTI-REPETITION MANDATE:** Never produce two consecutive videos/ads in the same visual style, color combination, pacing tier, or offer typography system. Rotate deliberately across all systems below.
2. **STRICT PEOPLE POLICY (ZERO EXCEPTIONS):**
   - **PEOPLE ALLOWED (`people_allowed: true`):** `fb_anatoliabolivia`, `fb_AnatoliaconceptSC`, `fb_anatoliaconcept_lp`, `tt_anatoliaconcept_s`, `tt_anatolia_concept_cbba` (and Anatolia Bolivia IG mirrors).
   - **NO PEOPLE ALLOWED (`people_allowed: false`):** `ig_casalfombras`, `ig_alfombras_turcas`, `ig_mundo_de_alfombras`. Only use segments explicitly verified `has_people: false`. Never touch `BLOCKED_HAS_PEOPLE` videos.
3. **ZERO CHEAP FLYERS:** Ban neon yellow/red starbursts, thick drop shadows, cluttered promo stickers, and CapCut 3D spin transitions. For 30–60% discounts use **Jaipur Rugs Luxury SALE** (`jaipur_sale`) or **Ruggable Performance Stack** (`ruggable_stack`).
4. **ALWAYS SPECIFY FULL CRAFT DIMENSIONS:** Every video/ad concept MUST explicitly define:
   - `camera_opening_0_2s` (from `references/camera_openings_and_transitions.md`)
   - `pacing_tier` (4–8s loop vs 15–28s DTC vs 25–45s editorial vs one-take luxury)
   - `transition_style` (`cut`, `dissolve`, `fadeblack`, `smoothleft`, or chapter color-block)
   - `color_grade` & `color_combo` (from `references/color_and_grading_palettes.md`)
   - `typography_system` & exact `.ttf` files (from `references/offer_typography_recipes.md`)
   - `sound_and_sfx` (from `references/sound_and_music_bible.md` using `brand_references/sfx/*.wav`)
5. **RENDER WITH `pro_renderer.py`:** Use `c:\\Users\\alios\\Downloads\\anatolia_video_factory\\scripts\\pro_renderer.py` to assemble verified catalog clips with real color grading, real `.ttf` typography overlays, transitions, and layered studio SFX automatically.

---

## Quick Command — Pro Automated Render (1 Command!)

```powershell
py -3.14 "c:\\Users\\alios\\Downloads\\anatolia_video_factory\\scripts\\pro_renderer.py" `
  --recipe "c:\\Users\\alios\\Downloads\\anatolia_video_factory\\recipes\\01_DARK_LUXURY_MARMOL_Y_ORO_9x16.json" `
  --grade rh_dark_luxury `
  --transition dissolve `
  --overlay nordic_gold `
  --headline "ESENCIA" `
  --subline "COLECCIÓN MÁRMOL & ORO"
```

Valid `--grade` presets: `nordic_chiaroscuro`, `zara_golden_editorial`, `ruggable_crisp_daylight`, `rh_dark_luxury`, `cctapis_gallery_rich`, `jaipur_warm_heritage`.
Valid `--overlay` styles: `jaipur_sale`, `ruggable_stack`, `zara_story`, `nordic_gold`, `cctapis_craft`, `none`.
Valid `--transition` styles: `cut`, `dissolve`, `fadeblack`, `smoothleft`, `wipeleft`.

---

## Complete Reference Library Inside This Skill

Read the relevant reference file before scripting, designing, or editing:
- `references/ad_blueprints_teardown.md` — Shot-by-shot Director Teardown of **18 real global benchmark Reels** (measured cuts, 0–2s openings, lighting, transitions, text, and Anatolia adaptations).
- `references/camera_openings_and_transitions.md` — **12 proven 0–2s Camera Openings**, empirical pacing rules, and 8 approved transitions (+ banned list).
- `references/sound_and_music_bible.md` — Complete Music BPM, Foley/ASMR, Voiceover & Mixing guide + **8 ready-to-use `.wav` SFX**.
- `references/color_and_grading_palettes.md` — **6 FFmpeg Color Grading filters** + **8 curated Ad Color Combinations**.
- `references/offer_typography_recipes.md` — Pixel-exact 9:16 layouts & `.ttf` font pairings for all **5 Offer & Cover Systems**.
- `references/social_benchmarks.md` — Live verified Instagram/Web reference URLs for all 11 global benchmark brands.
- `references/brand_tokens.json` — Machine-readable JSON of all extracted brand tokens.

## Workspace Asset Paths

- **Video Catalog (330 unique frame-analyzed videos):** `c:\\Users\\alios\\Downloads\\anatolia_video_factory\\analysis\\catalog.json`
- **Visual Video Explorer:** `c:\\Users\\alios\\Downloads\\anatolia_video_factory\\gallery.html`
- **Visual Brand & Reel Reference Board:** `c:\\Users\\alios\\Downloads\\anatolia_video_factory\\brand_references\\reference_board.html`
- **32 Local `.ttf` Fonts:** `c:\\Users\\alios\\Downloads\\anatolia_video_factory\\brand_references\\fonts\\`
- **8 Studio `.wav` SFX:** `c:\\Users\\alios\\Downloads\\anatolia_video_factory\\brand_references\\sfx\\`
- **Color Grading Presets JSON:** `c:\\Users\\alios\\Downloads\\anatolia_video_factory\\brand_references\\presets\\color_grades.json`
- **10 Validated Video Recipes:** `c:\\Users\\alios\\Downloads\\anatolia_video_factory\\recipes\\`
"""
pass  # SKILL.md v6 se edita a mano en agent_skill/anatolia-creative-director/ (no regenerar: volvía a la plantilla "libertad total")

# 6) Upgrade brand_references/reference_board.html with ALL new visual tabs:
#    - 5 Offer Typography Previews (live local .ttf)
#    - 8 Color Combinations & 6 FFmpeg Color Grades
#    - 8 Playable Studio SFX Audio Cards
#    - 18 Global Benchmark Reel Shot-by-Shot Teardowns WITH 4x3 Contact Sheets!
#    - 11 Global Brand DNA Cards
FONT_FACE_CSS = "".join(
    f"@font-face {{ font-family: '{f.stem}'; src: url('fonts/{f.name}') format('truetype'); font-display: swap; }}"
    for f in sorted(FONTS_DIR.glob("*.ttf"))
)

td_for_html = []
for t in teardowns:
    rel_sheet = Path(t["sheet_path"]).relative_to(REF_DIR).as_posix()
    td_for_html.append({
        "key": t["key"],
        "brand": t["brand"],
        "url": t["url"],
        "archetype": t["ad_archetype"],
        "dur": t["duration"],
        "shots": t["num_shots"],
        "avg": t["avg_shot_sec"],
        "opening": t["camera_opening_0_2s"],
        "moves": t.get("camera_movements") or [],
        "trans": t.get("transitions_detected") or [],
        "grade": t["lighting_and_color_grade"],
        "text": t["text_and_offer_design"],
        "pacing": t["pacing_strategy"],
        "why": t["why_it_works"],
        "adapt": t["anatolia_adaptation_recipe"],
        "sheet": rel_sheet,
    })

SFX_DESCRIPTIONS = {
    "sub_drop_obsidian.wav": "Golpe grave cinematográfico (0.15s) para titulares SALE / ESENCIA",
    "whoosh_soft_luxury.wav": "Whoosh sedoso de aire para disolvencias Zara Home / Nordic Knots",
    "whoosh_fast_whip.wav": "Latigazo rápido para Match-Cuts y comparativas A/B/C",
    "fabric_unroll_swell.wav": "Swell orgánico de lana/tela desplegándose (ASMR desenrollado)",
    "text_pop_clean.wav": "Micro-clic madera/fieltro para badges y precios Ruggable",
    "riser_warm_swell.wav": "Subida cálida 1.9s previa al reveal Antes -> Después",
    "shimmer_gold_chime.wav": "Brillo armónico dorado para cierre de logo ANATOLIA CONCEPT",
    "camera_shutter_soft.wav": "Obturador analógico suave para diarios visuales tipo Jacquemus",
}
sfx_html_data = [{"file": f, "desc": SFX_DESCRIPTIONS.get(f, "")} for f in sfx_list]

BOARD_HTML = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8" />
<title>Anatolia Concept — Production Bible, 18 Benchmark Reels, Color, SFX y Fuentes</title>
<style>
  {FONT_FACE_CSS}
  :root {{ --bg:#0c0d11; --card:#15171f; --border:#262936; --text:#eef0f6; --muted:#9aa0b4; --gold:#d4af68; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; font-family:'Inter-Regular',system-ui,sans-serif; background:var(--bg); color:var(--text); padding:24px; max-width:1520px; margin-inline:auto; }}
  h1 {{ font-family:'CormorantGaramond-SemiBold',serif; font-size:40px; margin:0 0 6px; color:var(--gold); }}
  h2 {{ font-family:'Jost-Medium',sans-serif; font-size:18px; letter-spacing:0.14em; text-transform:uppercase; color:#fff; margin:36px 0 14px; border-bottom:1px solid var(--border); padding-bottom:8px; }}
  .sub {{ color:var(--muted); font-size:14px; margin-bottom:20px; }}
  .nav {{ display:flex; flex-wrap:wrap; gap:8px; margin-bottom:22px; position:sticky; top:8px; z-index:20; background:rgba(12,13,17,.92); backdrop-filter:blur(8px); padding:10px; border-radius:10px; border:1px solid var(--border); }}
  .nav a {{ color:#e2e8f0; text-decoration:none; font-family:'Jost-Medium',sans-serif; font-size:12px; letter-spacing:0.1em; text-transform:uppercase; padding:6px 12px; border-radius:6px; background:#1c1f2b; }}
  .nav a:hover {{ background:var(--gold); color:#0c0d11; }}
  .offer-grid {{ display:grid; grid-template-columns:repeat(auto-fit, minmax(260px, 1fr)); gap:16px; }}
  .offer-card {{ border-radius:12px; overflow:hidden; border:1px solid var(--border); background:var(--card); display:flex; flex-direction:column; }}
  .offer-preview {{ height:250px; padding:20px; display:flex; flex-direction:column; justify-content:center; align-items:center; text-align:center; position:relative; }}
  .offer-meta {{ padding:14px; font-size:12.5px; color:#cbd5e1; display:flex; flex-direction:column; gap:6px; }}
  .combo-grid {{ display:grid; grid-template-columns:repeat(auto-fill, minmax(310px, 1fr)); gap:14px; }}
  .combo {{ background:var(--card); border:1px solid var(--border); border-radius:12px; overflow:hidden; }}
  .combo-bar {{ display:flex; height:54px; }}
  .combo-bar div {{ flex:1; display:flex; align-items:flex-end; justify-content:center; padding-bottom:4px; font-family:'SpaceMono-Regular',monospace; font-size:10px; text-shadow:0 1px 2px rgba(0,0,0,.7); }}
  .combo-body {{ padding:12px; font-size:12.5px; }}
  .sfx-grid {{ display:grid; grid-template-columns:repeat(auto-fill, minmax(320px, 1fr)); gap:12px; }}
  .sfx-card {{ background:var(--card); border:1px solid var(--border); border-radius:10px; padding:12px; display:flex; flex-direction:column; gap:8px; }}
  audio {{ width:100%; height:34px; }}
  .td-grid {{ display:grid; grid-template-columns:repeat(auto-fill, minmax(460px, 1fr)); gap:18px; }}
  .td-card {{ background:var(--card); border:1px solid var(--border); border-radius:12px; overflow:hidden; display:flex; flex-direction:column; }}
  .td-card img {{ width:100%; display:block; background:#000; }}
  .td-body {{ padding:14px; font-size:12.5px; display:flex; flex-direction:column; gap:7px; line-height:1.45; }}
  .brand-grid {{ display:grid; grid-template-columns:repeat(auto-fill, minmax(360px, 1fr)); gap:16px; }}
  .bcard {{ background:var(--card); border:1px solid var(--border); border-radius:12px; padding:15px; display:flex; flex-direction:column; gap:9px; }}
  .swatches {{ display:flex; gap:6px; flex-wrap:wrap; }}
  .sw {{ width:30px; height:30px; border-radius:6px; border:1px solid rgba(255,255,255,.18); }}
  .tag {{ font-family:'SpaceMono-Regular',monospace; font-size:11px; color:#a5b4fc; background:#101219; padding:3px 7px; border-radius:5px; display:inline-block; margin:2px 4px 2px 0; }}
  .pill {{ font-size:11px; padding:3px 8px; border-radius:999px; background:#242736; color:var(--gold); font-weight:600; }}
  .adapt {{ background:#11151d; border-left:3px solid var(--gold); padding:8px 10px; border-radius:0 6px 6px 0; color:#f1e6c8; }}
  a.lnk {{ color:var(--gold); text-decoration:none; font-size:12px; }}
  a.lnk:hover {{ text-decoration:underline; }}
</style>
</head>
<body>
  <h1>Anatolia Concept — Biblia Visual de Producción y Referencias Globales</h1>
  <div class="sub">18 Reels mundiales deconstruidos plano a plano &middot; 8 combinaciones de color + 6 color grades FFmpeg &middot; 8 SFX de estudio reproducibles &middot; 32 fuentes <code>.ttf</code> &middot; 5 sistemas de ofertas</div>

  <div class="nav">
    <a href="#ofertas">1. Ofertas &amp; Tipografía</a>
    <a href="#colores">2. Colores &amp; Color Grading</a>
    <a href="#sfx">3. Sonidos SFX (Escuchar)</a>
    <a href="#reels">4. 18 Reels Deconstruidos</a>
    <a href="#marcas">5. 11 Marcas ADN</a>
  </div>

  <h2 id="ofertas">1. Los 5 Sistemas Maestros de Ofertas y Portadas (Renderizados con tus .TTF)</h2>
  <div class="offer-grid">
    <div class="offer-card">
      <div class="offer-preview" style="background:radial-gradient(circle at 50% 40%, #3a231b, #0e0d0c 85%);">
        <div style="font-family:'Jost-Light'; font-size:12px; letter-spacing:0.28em; color:#fff;">ANATOLIA CONCEPT</div>
        <div style="font-family:'Jost-Bold'; font-size:60px; letter-spacing:0.08em; color:#fff; line-height:1.05; margin:6px 0;">SALE</div>
        <div style="font-family:'Manrope-Bold'; font-size:11px; letter-spacing:0.16em; color:#f6f4ef;">500+ ALFOMBRAS TURCAS &nbsp;|&nbsp; HASTA 50% OFF</div>
      </div>
      <div class="offer-meta"><b>Jaipur Rugs — Luxury SALE sin cajas</b><span>Descuentos 30–60% manteniendo estatus de lujo.</span><div><span class="tag">--overlay jaipur_sale</span></div></div>
    </div>
    <div class="offer-card">
      <div class="offer-preview" style="background:linear-gradient(155deg, #2a241f, #1a1817);">
        <div style="font-family:'PlayfairDisplay-RegularItalic'; font-size:23px; color:#f6f4ef;">Presentando</div>
        <div style="font-family:'Manrope-ExtraBold'; font-size:10.5px; letter-spacing:0.22em; color:#ebe8dd; margin:4px 0 2px;">FÁCIL LIMPIEZA · HIPOALERGÉNICA</div>
        <div style="font-family:'PlayfairDisplay-Bold'; font-size:42px; color:#fff; line-height:1;">SEDA TURCA</div>
        <div style="margin-top:14px; background:#934b32; color:#fff; font-family:'Manrope-Bold'; font-size:11px; letter-spacing:0.12em; padding:6px 14px;">2+ ALFOMBRAS · 15% OFF</div>
      </div>
      <div class="offer-meta"><b>Ruggable — High-CTR Performance</b><span>Pauta que vende: lanzamientos, 2x1, códigos.</span><div><span class="tag">--overlay ruggable_stack</span></div></div>
    </div>
    <div class="offer-card">
      <div class="offer-preview" style="background:linear-gradient(160deg, #4b3d33, #23221e);">
        <div style="font-family:'SpaceMono-Regular'; font-size:12px; letter-spacing:0.14em; color:#eceae2;">[ Historia 01 ]</div>
        <div style="font-family:'CormorantGaramond-SemiBold'; font-size:42px; color:#fff; margin:8px 0 4px;">Navidad en Casa</div>
        <div style="font-family:'CormorantGaramond-RegularItalic'; font-size:18px; color:#eceae2;">( Santa Cruz · Cochabamba · La Paz )</div>
      </div>
      <div class="offer-meta"><b>Zara Home — Editorial Story</b><span>Temporadas, Navidad y tours aspiracionales.</span><div><span class="tag">--overlay zara_story</span></div></div>
    </div>
    <div class="offer-card">
      <div class="offer-preview" style="background:radial-gradient(circle at 50% 45%, #2b241d, #121110 85%);">
        <div style="font-family:'Jost-Regular'; font-size:10px; letter-spacing:0.32em; color:#fcfaee; position:absolute; top:18px;">ANATOLIA CONCEPT</div>
        <div style="font-family:'CormorantGaramond-SemiBoldItalic'; font-size:58px; letter-spacing:0.04em; color:#d4af68;">ESENCIA</div>
        <div style="font-family:'Jost-Light'; font-size:10px; letter-spacing:0.24em; color:#aca69f; margin-top:6px;">COLECCIÓN MÁRMOL &amp; ORO</div>
      </div>
      <div class="offer-meta"><b>Nordic Knots + RH — Dark Luxury</b><span>Ticket alto, mármol y oro, 1 palabra protagónica.</span><div><span class="tag">--overlay nordic_gold</span></div></div>
    </div>
    <div class="offer-card">
      <div class="offer-preview" style="background:#8e0000;">
        <div style="font-family:'SpaceMono-Bold'; font-size:11px; letter-spacing:0.16em; color:#fdeee3;">CAPÍTULO 03 · OFICIO</div>
        <div style="font-family:'Jost-SemiBold'; font-size:34px; letter-spacing:0.06em; color:#fff; margin:8px 0;">HECHO A MEDIDA</div>
        <div style="font-family:'Inter-SemiBold'; font-size:12.5px; color:#f2ca56; margin-top:12px;">“Cada curva se corta y remalla a mano.”</div>
      </div>
      <div class="offer-meta"><b>cc-tapis + Nanimarquina — Arte</b><span>Anti-Beige, oficio real y subtítulos cine.</span><div><span class="tag">--overlay cctapis_craft</span></div></div>
    </div>
  </div>

  <h2 id="colores">2. Las 8 Combinaciones de Color + 6 Perfiles de Color Grading (FFmpeg)</h2>
  <div class="combo-grid" id="combos"></div>
  <div style="margin-top:16px;" class="combo-grid" id="grades"></div>

  <h2 id="sfx">3. Pack de 8 Sonidos SFX de Estudio (Click en Play Para Escuchar)</h2>
  <div class="sfx-grid" id="sfxGrid"></div>

  <h2 id="reels">4. Despiece Cinematográfico de 18 Reels Mundiales (Aperturas 0–2s, Ritmo, Transiciones y Luz)</h2>
  <div class="td-grid" id="teardowns"></div>

  <h2 id="marcas">5. ADN Técnico de las 11 Marcas Referentes</h2>
  <div class="brand-grid" id="brands"></div>

<script>
const COMBOS = {json.dumps(presets["color_combinations_for_ads"], ensure_ascii=False)};
const GRADES = {json.dumps(presets["color_grades"], ensure_ascii=False)};
const SFX = {json.dumps(sfx_html_data, ensure_ascii=False)};
const TDS = {json.dumps(td_for_html, ensure_ascii=False)};
const BRANDS = {json.dumps(dna["brands"], ensure_ascii=False)};

document.getElementById('combos').innerHTML = COMBOS.map(c => `
  <div class="combo">
    <div class="combo-bar">
      <div style="background:${{c.bg}};color:#fff">${{c.bg}}</div>
      <div style="background:${{c.card}};color:#fff">${{c.card}}</div>
      <div style="background:${{c.text}};color:#111">${{c.text}}</div>
      <div style="background:${{c.accent}};color:#fff">${{c.accent}}</div>
    </div>
    <div class="combo-body">
      <b>${{c.name}}</b> <span class="pill">${{c.ref}}</span><br/>
      <span style="color:#9aa0b4;">${{c.use}}</span>
    </div>
  </div>
`).join('');

document.getElementById('grades').innerHTML = Object.entries(GRADES).map(([k, g]) => `
  <div class="combo" style="padding:12px;">
    <div><span class="tag">--grade ${{k}}</span> <span class="pill">${{g.brand_ref}}</span></div>
    <div style="font-size:12.5px;color:#dce1ee;margin:6px 0;">${{g.mood}}</div>
    <div style="font-family:'SpaceMono-Regular',monospace;font-size:10.5px;color:#9aa0b4;word-break:break-all;">${{g.ffmpeg_vf}}</div>
  </div>
`).join('');

document.getElementById('sfxGrid').innerHTML = SFX.map(s => `
  <div class="sfx-card">
    <div><span class="tag">${{s.file}}</span></div>
    <div style="font-size:12.5px;color:#cbd5e1;">${{s.desc}}</div>
    <audio controls preload="none" src="sfx/${{s.file}}"></audio>
  </div>
`).join('');

document.getElementById('teardowns').innerHTML = TDS.map(t => `
  <div class="td-card">
    <a href="${{t.url}}" target="_blank"><img loading="lazy" src="${{t.sheet}}" alt="${{t.key}}" /></a>
    <div class="td-body">
      <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;">
        <b style="font-size:14px;color:#fff;">${{t.brand.toUpperCase()}} · ${{t.archetype}}</b>
        <span class="pill">${{t.dur}}s · ${{t.shots}} planos · ${{t.avg}}s/corte</span>
      </div>
      <div><b>Apertura 0–2s:</b> ${{t.opening}}</div>
      <div><b>Cámara:</b> ${{t.moves.join(' · ')}}</div>
      <div><b>Transiciones:</b> ${{t.trans.join(' · ')}}</div>
      <div><b>Luz &amp; Color:</b> ${{t.grade}}</div>
      <div><b>Texto / Oferta:</b> ${{t.text}}</div>
      <div><b>Por qué funciona:</b> ${{t.why}}</div>
      <div class="adapt"><b>Adaptación Anatolia:</b> ${{t.adapt}}</div>
      <a class="lnk" href="${{t.url}}" target="_blank">Ver Reel original en Instagram &rarr;</a>
    </div>
  </div>
`).join('');

document.getElementById('brands').innerHTML = BRANDS.map(b => `
  <div class="bcard">
    <div style="display:flex;justify-content:space-between;align-items:baseline;">
      <b style="font-size:17px;color:#fff;">${{b.name}} <span style="font-size:12px;color:#9aa0b4;font-weight:400;">(${{b.country}})</span></b>
      <span class="pill">${{b.category}}</span>
    </div>
    <div class="swatches">${{b.palette.map(h => `<div class="sw" style="background:${{h}}" title="${{h}}"></div>`).join('')}}</div>
    <div>${{b.free_ttf_match.map(f => `<span class="tag">${{f}}</span>`).join('')}}</div>
    <div style="font-size:12.5px;color:#dce1ee;">${{b.what_to_steal}}</div>
  </div>
`).join('');
</script>
</body>
</html>"""
(REF_DIR / "reference_board.html").write_text(BOARD_HTML, encoding="utf-8")

print("=== UPGRADED FULL PRODUCTION BIBLE & REFERENCE BOARD ===")
print("  Skill refs:", sorted(p.name for p in SKILL_REF.glob("*")))
print("  Board HTML:", REF_DIR / "reference_board.html")
