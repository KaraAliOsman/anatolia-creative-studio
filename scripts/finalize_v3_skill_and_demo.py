#!/usr/bin/env python3
"""
Finalizes Anatolia Creative Director Skill v3.0:
  1. Generates references/music_library_pro_index.md from all 70 high-taste tracks
  2. Writes master v3.0 SKILL.md linking all 10 reference bibles + strict 1.00x 30fps smoothness & high-taste laws
  3. Upgrades brand_references/reference_board.html Jukebox to the new 70-track high-taste music_library_pro/
  4. Syncs the Skill into C:\\Users\\alios\\.agents\\skills\\anatolia-creative-director so ALL future Antigravity agents auto-load it
  5. Renders 2 butter-smooth 30fps commercial demos via master_ad_engine.py:
       - AD_01_OFERTA_50_OFF_VOZ_Y_DEEP_HOUSE_30fps.mp4 (with voiceover + sidechain ducking + Jaipur Clean Sale)
       - AD_02_ANTI_BEIGE_ORGANIC_GROOVE_30fps.mp4      (energetic modern Anatolian Organic House + Ruggable stack, no voice)
"""

import json
import shutil
import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(r"c:\Users\alios\Downloads\anatolia_video_factory")
REF_DIR = BASE_DIR / "brand_references"
SKILL_DIR = BASE_DIR / "agent_skill" / "anatolia-creative-director"
SKILL_REF = SKILL_DIR / "references"
GLOBAL_SKILL_DIR = Path(r"C:\Users\alios\.agents\skills\anatolia-creative-director")
MUSIC_PRO = json.loads((BASE_DIR / "music_library_pro" / "music_catalog.json").read_text(encoding="utf-8"))
ADS_DIR = BASE_DIR / "commercial_ads"
ADS_DIR.mkdir(exist_ok=True)

# 1) Write references/music_library_pro_index.md
m_lines = [
    f"# Biblioteca Musical PRO de Alto Taste ({len(MUSIC_PRO['tracks'])} Canciones en 8 Playlists)",
    "",
    "Ubicación: `c:\\Users\\alios\\Downloads\\anatolia_video_factory\\music_library_pro\\`",
    "Todas las pistas pasaron filtro estricto anti-música amateur/triste/corporativa y tienen medidos `est_bpm`, `groove_score` (1–10) y `best_start_sec`.",
    "",
]
for pl in MUSIC_PRO["playlists"]:
    trks = [t for t in MUSIC_PRO["tracks"] if t["playlist_id"] == pl["id"]]
    m_lines.extend([
        f"## {pl['name']} (`{pl['id']}` — {len(trks)} pistas)",
        f"- **Marcas referentes:** {pl['brands_ref']}",
        f"- **Uso ideal:** {pl['use_for']}",
        f"- **Compatibilidad con voz en off:** {pl['voiceover_fit']}",
        "",
        "| # | Archivo (`.mp3`) | Dur | BPM~ | Groove | Mejor Inicio | Energía |",
        "| :-: | :--- | :---: | :---: | :---: | :---: | :--- |",
    ])
    for i, t in enumerate(trks, 1):
        fname = Path(t["file_path"]).name
        m_lines.append(f"| {i} | `{fname}` | {t['duration']}s | {t['est_bpm']} | {t['groove_score']}/10 | `{t['best_start_sec']}s` | {t['mood_energy']} |")
    m_lines.append("")
(SKILL_REF / "music_library_pro_index.md").write_text("\n".join(m_lines), encoding="utf-8")

# 2) Write clean, authoritative v3.0 SKILL.md
SKILL_V3 = """---
name: anatolia-creative-director
description: Production-Grade Creative Director, Cross-Video Remix Editor, High-Taste Offer Designer, and Voiceover Ad Architect for Anatolia Concept (Bolivia: Cochabamba, Santa Cruz, La Paz). Load this skill whenever combining clips across videos, scripting/producing discount & offer ads, adding commercial voiceover with music ducking, choosing high-taste music, or building Reels/TikTok/Meta Ads for Anatolia Concept.
---

# Anatolia Concept — Master Creative Director Skill (v3.0)

## Non-Negotiable Production Laws (Read Before Any Edit or Script)

1. **BUTTER-SMOOTH NATIVE FRAMERATE (`1.00x` ALWAYS):**
   - **NEVER** slow down `24–30 fps` clips using `setpts` (it duplicates frames and looks like choppy 10fps!). Always render at **native `1.00x` 30fps** (`master_ad_engine.py`). Slow motion is ONLY permitted on verified `>= 50/60 fps` native footage.
2. **DYNAMIC ACCORDION RHYTHM (NEITHER CHAOTIC NOR SLEEPY):**
   - Never flash chaotic 1-second cuts with whoosh spam, AND never drag monotonous 7-second static pans with sad music.
   - Use **dynamic varied shot lengths** (`1.8s` hook -> `2.8–3.2s` establish -> `2.0s` tactile macro -> `3.0–3.5s` room reveal -> `3.2s` clean offer endcard) cutting on real musical beats! Read `references/taste_and_rhythm_bible.md`.
3. **CROSS-VIDEO REMIX CONTINUITY (COMBINING DIFFERENT SOURCE VIDEOS SEAMLESSLY):**
   - When combining clips from FB + IG + TikTok into one brand-new ad, obey the **4 Continuity Locks** in `references/cross_video_remix_grammar.md`: (1) Alternate shot scale (`Wide -> Medium -> Macro -> Wide`), (2) Match camera motion direction, (3) Group within ONE chromatic/rug family, (4) Apply a unified benchmark color grade (`presets/color_grades.json`) so all clips look shot on the same camera.
   - Pull clean unbroken spans from `c:\\Users\\alios\\Downloads\\anatolia_video_factory\\analysis\\unbroken_long_shots.json` (201 verified unbroken shots).
4. **STRICT PEOPLE POLICY (ZERO EXCEPTIONS):**
   - **PEOPLE ALLOWED (`people_allowed: true`):** `fb_anatoliabolivia`, `fb_AnatoliaconceptSC`, `fb_anatoliaconcept_lp`, `tt_anatoliaconcept_s`, `tt_anatolia_concept_cbba` (+ Anatolia Bolivia IG mirrors).
   - **NO PEOPLE ALLOWED (`people_allowed: false`):** `ig_casalfombras`, `ig_alfombras_turcas`, `ig_mundo_de_alfombras`, `tt_anatoliaconcept` (Lima-Peru). Only use segments explicitly verified `has_people: false`. Never touch `BLOCKED_HAS_PEOPLE`.
5. **HIGH-TASTE OFFERS & VOICEOVER DUCKING:**
   - Ban cheap radio shouting (*"¡¡NO TE LO PIERDAS!!"*), neon starbursts, and walls of subtitle text.
   - On screen: show ONLY **2–4 power words** synced to the voiceover + a high-taste Offer Card (`jaipur_sale`, `ruggable_offer`, `nordic_gold`, `zara_editorial`) using our **32 local `.ttf` fonts** in `brand_references/fonts/`.
   - Audio mix: Voiceover at `-14 LUFS`, music from `music_library_pro/` ducked `-12 dB` automatically via FFmpeg `sidechaincompress`, lifting smoothly on hooks, pauses, and the final offer card. Read `references/voiceover_and_offer_playbook.md`.
6. **HIGH-TASTE MUSIC ONLY (`music_library_pro/`):**
   - ALWAYS pick from the **70 curated high-taste tracks** in `references/music_library_pro_index.md` (`01_fashion_house_runway`, `02_anatolian_organic_house`, `03_editorial_neosoul_rhodes`, `04_dark_luxury_minimal_pulse`, `05_modern_cinematic_pulse`, `06_french_bossa_chic`, `07_dtc_commercial_groove`, `08_december_hotel_jazz`).
   - NEVER use cheesy sad crying piano, corporate ukulele, or generic epic trailers.

---

## Primary Production Command (`master_ad_engine.py`)

```powershell
py -3.14 "c:\\Users\\alios\\Downloads\\anatolia_video_factory\\scripts\\master_ad_engine.py" --ad "<path_to_ad_spec.json>"
```

Supports native `1.00x` 30fps, per-clip `cut`/`dissolve`, benchmark color grades, kinetic 2-4 word overlays, luxury Offer End Cards, and real voiceover (`voiceover_path` from ElevenLabs/human OR `tts_text` preview) with automatic `sidechaincompress` music ducking.

---

## Complete Reference Modules Inside This Skill (`references/`)

| Reference File | What It Teaches Your Agent |
| :--- | :--- |
| `references/cross_video_remix_grammar.md` | Native 30fps laws, FB+IG+TikTok optical harmonization, 4 Continuity Locks, 6 proven cross-video remix architectures. |
| `references/taste_and_rhythm_bible.md` | 7-dimension High-Taste vs Amateur checklist, 5 dynamic pacing curves, music selection & blacklist rules. |
| `references/voiceover_and_offer_playbook.md` | Exact VO word budgets (`15s/22s/30s`), 4 Voice Personas, ElevenLabs params, FFmpeg ducking, 4 high-taste Offer Templates, **8 complete Bolivia VO+Offer ad scripts**. |
| `references/music_library_pro_index.md` | Full index of **70 installed high-taste music tracks** across 8 playlists with BPM, `groove_score`, `voiceover_fit`, and `best_start_sec`. |
| `references/ad_blueprints_teardown.md` | Director shot-by-shot teardown of **18 global benchmark Reels** (Nordic Knots, Ruggable, cc-tapis, Jaipur, Nanimarquina, Zara Home, Jacquemus, Loewe). |
| `references/forensic_audio_music_analysis.md` | Measured BPM, spectral warmth (Hz), speech %, and real transcripts of the 18 global benchmark Reels. |
| `references/offer_typography_recipes.md` | Pixel-exact 9:16 safe-zone layouts & `.ttf` font pairings for all 5 benchmark offer/cover systems. |
| `references/color_and_grading_palettes.md` | 6 executable FFmpeg color grading filters + 8 curated multi-color ad palettes. |
| `references/camera_openings_and_transitions.md` | 12 proven 0–2s camera openings + 8 approved transitions (+ banned list). |
| `references/social_benchmarks.md` | Verified live Instagram & Web URLs across 11 global benchmark brands. |
| `references/brand_tokens.json` | Machine-readable JSON of all extracted brand fonts, HEX palettes, radii, and copy tokens. |

## Workspace Asset Map

- **Video Catalog (330 unique frame-analyzed videos):** `c:\\Users\\alios\\Downloads\\anatolia_video_factory\\analysis\\catalog.json`
- **201 Verified Unbroken Single-Take Shots:** `c:\\Users\\alios\\Downloads\\anatolia_video_factory\\analysis\\unbroken_long_shots.json`
- **70 High-Taste Music Tracks (`music_library_pro/`):** `c:\\Users\\alios\\Downloads\\anatolia_video_factory\\music_library_pro\\music_catalog.json`
- **32 Commercial-Free `.ttf` Fonts:** `c:\\Users\\alios\\Downloads\\anatolia_video_factory\\brand_references\\fonts\\`
- **8 Studio `.wav` SFX:** `c:\\Users\\alios\\Downloads\\anatolia_video_factory\\brand_references\\sfx\\`
- **Visual Video Explorer:** `c:\\Users\\alios\\Downloads\\anatolia_video_factory\\gallery.html`
- **Visual Brand, Reel & Music Reference Board:** `c:\\Users\\alios\\Downloads\\anatolia_video_factory\\brand_references\\reference_board.html`
"""
(SKILL_DIR / "SKILL.md").write_text(SKILL_V3, encoding="utf-8")

# 3) Sync Skill globally to C:\Users\alios\.agents\skills\anatolia-creative-director
if GLOBAL_SKILL_DIR.exists():
    shutil.rmtree(GLOBAL_SKILL_DIR)
shutil.copytree(SKILL_DIR, GLOBAL_SKILL_DIR)
print(f"[SKILL SYNCED GLOBALLY] -> {GLOBAL_SKILL_DIR}")

# 4) Upgrade reference_board.html Jukebox to the new 70-track music_library_pro/
board_path = REF_DIR / "reference_board.html"
html = board_path.read_text(encoding="utf-8")
# Replace old jukebox section & script cleanly
marker = '<h2 id="musica">'
if marker in html:
    idx = html.index(marker)
    script_idx = html.index("<script>", idx)
    # Keep everything before <h2 id="musica"> and rebuild the bottom section + script cleanly
    # Actually safer: just replace the MUSIC constant & src path!
    old_start = html.index("const MUSIC = ")
    old_end = html.index("</script>", old_start)
    new_js = f"""const MUSIC = {json.dumps(MUSIC_PRO, ensure_ascii=False)};
const plSel = document.getElementById('fPl');
const plDesc = document.getElementById('plDesc');
const mGrid = document.getElementById('musicGrid');
plSel.innerHTML = `<option value="">Todas las playlists PRO (${{MUSIC.tracks.length}} pistas de alto taste)</option>`;
MUSIC.playlists.forEach(p => plSel.innerHTML += `<option value="${{p.id}}">${{p.name}} (${{p.brands_ref}})</option>`);
function renderMusic() {{
  const pid = plSel.value;
  const pObj = MUSIC.playlists.find(p => p.id === pid);
  plDesc.textContent = pObj ? `${{pObj.use_for}} · Voz en off: ${{pObj.voiceover_fit}}` : '70 pistas seleccionadas de alto taste editorial y comercial (cero música amateur/triste).';
  const list = MUSIC.tracks.filter(t => !pid || t.playlist_id === pid);
  mGrid.innerHTML = list.map(t => `
    <div class="sfx-card">
      <div style="display:flex;justify-content:space-between;gap:6px;align-items:center;">
        <b style="font-size:12.5px;color:#fff;">${{t.title.slice(0,56)}}</b>
        <span class="pill">BPM~${{t.est_bpm}} · G:${{t.groove_score}}</span>
      </div>
      <div style="font-size:11.5px;color:#9aa0b4;">${{t.playlist_name}} &middot; ${{t.duration}}s &middot; inicio: <b style="color:#d4af68;">${{t.best_start_sec}}s</b> &middot; ${{t.mood_energy}}</div>
      <audio controls preload="none" src="../music_library_pro/${{t.rel_path}}"></audio>
    </div>
  `).join('');
}}
plSel.onchange = renderMusic;
renderMusic();
"""
    html = html[:old_start] + new_js + html[old_end:]
    html = html.replace("59 Canciones en 6 Playlists", f"{len(MUSIC_PRO['tracks'])} Canciones PRO en 8 Playlists")
    html = html.replace("6. 59 Músicas (Jukebox)", f"6. {len(MUSIC_PRO['tracks'])} Músicas PRO (Jukebox)")
    board_path.write_text(html, encoding="utf-8")
    print(f"[BOARD UPDATED] 70-track High-Taste Jukebox live -> {board_path}")

# 5) Pick top groove tracks from music_library_pro & render 2 butter-smooth 30fps commercial demos!
def best_track(pl_id: str):
    trks = [t for t in MUSIC_PRO["tracks"] if t["playlist_id"] == pl_id]
    trks.sort(key=lambda x: x.get("groove_score", 0), reverse=True)
    return trks[0]

t_house = best_track("01_fashion_house_runway")
t_anatolia = best_track("02_anatolian_organic_house")
print(f"Selected House track:    {t_house['title']} (groove={t_house['groove_score']})")
print(f"Selected Anatolia track: {t_anatolia['title']} (groove={t_anatolia['groove_score']})")

ADS = [
    {
        "output_name": "AD_01_OFERTA_50_OFF_VOZ_Y_DEEP_HOUSE_30fps",
        "grade": "ruggable_crisp_daylight",
        "style": "jaipur_sale",
        "music_path": t_house["file_path"],
        "music_start": t_house["best_start_sec"],
        "voiceover_delay": 0.45,
        "tts_voice": "es-BO-SofiaNeural",
        "tts_text": "Una sola alfombra cambia por completo la luz de tu sala. Descubre nuestra colección turca en Cochabamba, Santa Cruz y La Paz. Esta semana, hasta cincuenta por ciento de descuento en piezas seleccionadas. Escríbenos ahora y renueva tu espacio.",
        "clips": [
            # Dynamic Accordion Rhythm at STRICT 1.00x native 30fps! Wide -> Macro -> Wide -> Detail -> Hero!
            {"key": "fb_AnatoliaconceptSC/1649910816557600", "start": 2.4, "end": 5.2, "has_people": False, "transition_out": "cut"},
            {"key": "ig_alfombras_turcas/DeaZDe9iooG", "start": 4.8, "end": 7.0, "has_people": False, "transition_out": "cut"},
            {"key": "tt_anatoliaconcept_s/7637924755328273684", "start": 0.6, "end": 3.8, "has_people": False, "transition_out": "dissolve"},
            {"key": "ig_casalfombras/DSk-E7lgegZ", "start": 0.4, "end": 3.2, "has_people": False, "transition_out": "cut"},
            {"key": "ig_alfombras_turcas/DaeBzg-D5mT", "start": 3.2, "end": 6.2, "has_people": False, "transition_out": "dissolve"},
            {"key": "fb_anatoliabolivia/569306829336455", "start": 1.2, "end": 5.2, "has_people": False, "transition_out": "cut"},
        ],
        "overlays": [
            {"start": 0.4, "end": 2.6, "eyebrow": "ANATOLIA CONCEPT", "headline": "CAMBIA TU LUZ", "badge": ""},
            {"start": 5.2, "end": 8.4, "eyebrow": "DISEÑO TURCO", "headline": "TEXTURA REAL", "badge": "SALA · COMEDOR · DORMITORIO"},
            {"start": 11.2, "end": 14.4, "eyebrow": "SOLO ESTA SEMANA", "headline": "HASTA 50% OFF", "badge": "PIEZAS SELECCIONADAS"},
        ],
        "endcard": {
            "duration": 3.4,
            "eyebrow": "ANATOLIA CONCEPT",
            "big_offer": "HASTA 50% OFF",
            "details": "500+ ALFOMBRAS TURCAS  |  STOCK INMEDIATO",
            "cities": "COCHABAMBA  ·  SANTA CRUZ  ·  LA PAZ",
            "cta": "ESCRÍBENOS POR WHATSAPP",
        },
    },
    {
        "output_name": "AD_02_ANTI_BEIGE_ANATOLIA_ORGANIC_30fps",
        "grade": "cctapis_gallery_rich",
        "style": "ruggable_offer",
        "music_path": t_anatolia["file_path"],
        "music_start": t_anatolia["best_start_sec"],
        "clips": [
            {"key": "ig_mundo_de_alfombras/CwyejfUJBNB", "start": 16.5, "end": 18.8, "has_people": False, "transition_out": "cut"},
            {"key": "tt_anatoliaconcept/7534483677875572024", "start": 2.0, "end": 4.8, "has_people": False, "transition_out": "cut"},
            {"key": "tt_anatoliaconcept/7626900505473731861", "start": 12.0, "end": 15.0, "has_people": False, "transition_out": "dissolve"},
            {"key": "ig_mundo_de_alfombras/C2K6kGoJ5Bk", "start": 20.5, "end": 23.2, "has_people": False, "transition_out": "cut"},
            {"key": "ig_mundo_de_alfombras/Cu-oKPFJLq4", "start": 51.0, "end": 54.4, "has_people": False, "transition_out": "dissolve"},
            {"key": "fb_AnatoliaconceptSC/1574520983582936", "start": 0.5, "end": 4.2, "has_people": False, "transition_out": "cut"},
        ],
        "overlays": [
            {"start": 0.3, "end": 2.2, "eyebrow": "MANIFIESTO DE COLOR", "headline": "Adiós al Beige", "badge": ""},
            {"start": 5.2, "end": 8.0, "eyebrow": "COLECCIÓN DE AUTOR", "headline": "Arte en el Piso", "badge": "KAZAK · TABRIZ · KILIM"},
            {"start": 11.0, "end": 13.8, "eyebrow": "PROMO COMBINADA", "headline": "2+ Alfombras", "badge": "20% OFF EXTRA"},
        ],
        "endcard": {
            "duration": 3.2,
            "eyebrow": "ANATOLIA CONCEPT",
            "big_offer": "20% OFF",
            "details": "LLEVANDO 2 O MÁS PIEZAS DE COLECCIÓN",
            "cities": "COCHABAMBA  ·  SANTA CRUZ  ·  LA PAZ",
            "cta": "PIDE TU CATÁLOGO AHORA",
        },
    },
]

engine = BASE_DIR / "scripts" / "master_ad_engine.py"
for ad in ADS:
    p = ADS_DIR / f"{ad['output_name']}.json"
    p.write_text(json.dumps(ad, ensure_ascii=False, indent=2), encoding="utf-8")
    subprocess.run([sys.executable, str(engine), "--ad", str(p)], check=True)
