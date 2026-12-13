# Anatolia Concept — Estudio Creativo Frontier (GPT-6.3-Astra · Claude · Gemini)

Carpeta de trabajo: `C:\Users\alios\Downloads\anatolia_video_factory\`
Responde siempre en español: primero la propuesta o entrega, después el detalle.

## Punto de Entrada Creativo (Sin Restricciones Innecesarias)
1. Lee la skill **`agent_skill/anatolia-creative-director/SKILL.md` (v8.0 — GPT-6.3-Astra Edition)** y `references/higgsfield_runway_playbook.md`.
2. Tienes libertad creativa total: mira los videos reales (`raw/`), escucha el audio/música (`music_library_pro/` y `engine/music/`), edita y diseña en **HyperFrames** (`~/.agents/skills/hyperframes/SKILL.md`) y complementa quirúrgicamente con **Higgsfield** o **Runway** cuando eleve el nivel cinematográfico.
3. Únicos 3 límites reales:
   - **Personas y origen:** Bolivia (`fb_anatoliabolivia`, `fb_AnatoliaconceptSC`, `fb_anatoliaconcept_lp`, `tt_anatoliaconcept_s`, `tt_anatolia_concept_cbba`, IG Bolivia, `local_bolivia_*`) = personas SÍ; Chile (`*_cl`) = solo campañas de Chile; Externas/Perú (`ig_casalfombras`, `ig_alfombras_turcas`, `ig_mundo_de_alfombras`, `ig_anatolia_concept_pe`, `fb_casaalfombras`, `fb_alfombras_turcas`, `fb_anatoliaconcept_pe`, `tt_anatoliaconcept`, `tt_casalfombras`, `tt_alfombras_turcas`, `tt_alfombrasturcas`, `local_externa_*`) = **CERO personas y CERO referencias a Perú**.
   - **Cero AI slop:** nada de SVGs dibujados, cajas/píldoras, marcos dorados ni tarjetas negras con brillo dorado. Minimalismo editorial real inspirado en los **76 Reels referentes** (`brand_references/benchmark_sheets_16/` — *Stepevi, Dhoku, Haremlique Istanbul, Vakko Home, Beymen, Mudo Concept, Nordic Knots, Zara Home, Jacquemus, Loewe*).
   - **Fidelidad y QA visual:** solo ofertas/fechas del brief, fluidez real (`24–30 fps` a `1.0×`), cero TTS robótico y revisión visual del render final.

## Biblioteca Masiva Lista en Disco
- **Videos propios y hermanos (`raw/`):** **2,588 `.mp4`** (**1,815 únicos** tras deduplicación `dHash` · **1,763 aprobados**), 100% con hojas de **16 fotogramas** (`contact_sheets_16/`), descripción factual, gancho, idea creativa y nota Higgsfield/Runway (`analysis/video_descriptions_master.json`, `analysis/video_descriptions_by_account/`).
- **Banco maestro de ideas y mezclas:** `analysis/banco_de_ideas_y_mezclas.md` (8 estilos cross-video + 20 propuestas originales con claves reales).
- **Música curada (`122` pistas reales, cero stock YouTube):** `music_library_pro/music_catalog.json` (97 pistas en 10 playlists) + `engine/music/catalog.json` (25 pistas con beats).
- **Referentes, fuentes y SFX:** `brand_references/benchmark_sheets_16/` (76 Reels), `brand_references/fonts/` (32 `.ttf`), `brand_references/sfx/` (8 `.wav`).

```powershell
# Exploración rápida (herramientas opcionales de apoyo, nunca bloqueantes)
py -3.14 scripts/query_assets.py videos --search "sala" --no-people
py -3.14 scripts/query_assets.py describe <cuenta/id>
py -3.14 scripts/query_assets.py longshots --min-dur 4.0 --no-people
py -3.14 scripts/query_assets.py music --playlist 01_istanbul_anatolian_modern
py -3.14 scripts/query_assets.py benchmarks --brand stepevi
```
