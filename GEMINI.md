# Anatolia Concept — Estudio Creativo Unificado (Multi-Agente: Claude · GPT/Codex-LB · Gemini)

Carpeta de trabajo: `C:\Users\alios\Downloads\anatolia_video_factory\`
Responde siempre en español: primero la respuesta, después el detalle.

## Antes de empezar cualquier video, campaña, guion o diseño
1. Lee la skill unificada **`agent_skill/anatolia-creative-director/SKILL.md` (v7.0)**, junto con `references/reglas_del_cliente.md` y `references/direcciones_de_arte.md`.
2. Motor de video y animación por defecto: **HyperFrames** (`~/.agents/skills/hyperframes/SKILL.md` · `engine/engine.py` para specs JSON rápidos o composiciones HTML/CSS/GSAP a mano cuando la idea lo pida).
3. Principio estético: **minimalismo editorial real** (cero SVGs dibujados, cero marcos/píldoras/cajas decorativas, cero tarjetas negras con brillo dorado AI). Referentes reales: **76 Reels** en `brand_references/benchmark_sheets_16/` (8 casas turcas top: **Stepevi, Dhoku, Haremlique Istanbul, Vakko Home, Beymen, Mudo Concept, Kaşmir Home, Merinos** + Nordic Knots, Zara Home, Jacquemus, Loewe, cc-tapis, Jaipur Rugs).

## Activos y Comandos Clave
- **Videos propios (`raw/`):** 1,088 `.mp4` (621 únicos con descripciones factuales, captions originales y hojas de **16 fotogramas** en `contact_sheets_16/`).
- **Política estricta de personas:** Bolivia (`fb_anatoliabolivia`, `fb_AnatoliaconceptSC`, `fb_anatoliaconcept_lp`, `tt_anatoliaconcept_s`, `tt_anatolia_concept_cbba`, IG Bolivia) = personas SÍ. Externas/Perú (`ig_casalfombras`, `ig_alfombras_turcas`, `ig_mundo_de_alfombras`, `tt_anatoliaconcept`) = **CERO personas y CERO referencias a Perú**.
- **Música curada (122 pistas, cero stock de YouTube):** 25 pistas con beats en `engine/music/catalog.json` + 97 pistas en `music_library_pro/music_catalog.json` (escena moderna de Estambul/Anatolia, atelier turco, Khruangbin, piano felt europeo, jazz real + 3 playlists `ADS_SAFE_INSTRUMENTAL`). Ambas funcionan directo en `engine/engine.py`.
- **Fuentes y SFX:** `brand_references/fonts/` (32 `.ttf`), `engine/assets/fonts/` (`Clash Display`, `Satoshi`, `Inter Tight`), `brand_references/sfx/` (8 `.wav`).

```powershell
# 1. Historial y selección fresca (anti-repetición obligatoria)
py -3.14 scripts/shot_ledger.py directions --store cbba
py -3.14 scripts/shot_ledger.py pick --store cbba --search "comedor" --no-people

# 2. Dossiers completos, planos continuos scdet, música y 76 referentes
py -3.14 scripts/query_assets.py describe <cuenta/id>
py -3.14 scripts/query_assets.py longshots --min-dur 4.0 --no-people
py -3.14 scripts/query_assets.py music --playlist 01_istanbul_anatolian_modern
py -3.14 scripts/query_assets.py benchmarks --brand stepevi

# 3. Construir, validar compuertas, renderizar y pasar QA
py -3.14 scripts/shot_ledger.py check engine/specs/<id>.json --store cbba
py -3.14 engine/engine.py snap engine/specs/<id>.json
py -3.14 engine/engine.py render engine/specs/<id>.json
py -3.14 scripts/qa_video.py renders/pro/cbba/<id>.mp4 --family <pieza> --target 15-30
```
