#!/usr/bin/env python3
"""
Finalizes the Anatolia Creative Director Skill & Reference Board with:
  1. forensic_audio_music_analysis.md (all 18 benchmark Reels' real BPM, Hz timbre, speech%, scripts)
  2. music_library_index.md (all 59 installed royalty-free tracks with exact paths & best_start_sec)
  3. Updated SKILL.md enforcing the Anti-Chaos / 3-Act Slow Cinema Law + cinema_director_renderer.py
  4. Adds an interactive 59-track Playable Music Jukebox tab to brand_references/reference_board.html
"""

import json
from pathlib import Path

BASE_DIR = Path(r"c:\Users\alios\Downloads\anatolia_video_factory")
REF_DIR = BASE_DIR / "brand_references"
SKILL_DIR = BASE_DIR / "agent_skill" / "anatolia-creative-director"
SKILL_REF = SKILL_DIR / "references"
MUSIC_CAT = json.loads((BASE_DIR / "music_library" / "music_catalog.json").read_text(encoding="utf-8"))
FORENSICS = json.loads((REF_DIR / "benchmark_audio_forensics.json").read_text(encoding="utf-8"))

# 1) forensic_audio_music_analysis.md
f_lines = [
    "# Análisis Forense de Audio, Música y Guiones (18 Reels Mundiales)",
    "",
    "Medición real con `FFmpeg` (BPM estimado, centroide espectral en Hz, contraste dinámico) + transcripción automática con `faster-whisper` sobre los 18 Reels descargados de las marcas líderes.",
    "",
    "## Leyes Empíricas Descubiertas (Para Que Ningún Video de Anatolia Se Sienta Caótico)",
    "",
    "1. **El lujo casi siempre usa `0% voz` (53% de los Reels top):** Nordic Knots, Jaipur SALE, Jaipur Candlelit, Nanimarquina, cc-tapis (335K vistas) y Loewe (2.9M vistas) confían 100% en música cálida + plano continuo + silencio visual.",
    "2. **La regla de oro del timbre cálido (`< 1,650 Hz`):** TODAS las marcas de lujo (Jaipur 1,239 Hz, Nanimarquina 1,245 Hz, Nordic Knots 1,279 Hz, Loewe 1,307 Hz, cc-tapis 1,392 Hz, Zara Home 1,577 Hz) eligen música de frecuencias cálidas (piano, cello, cuerdas, ambient grave). Solo Ruggable (2,457 Hz) y comedia Jacquemus (2,268 Hz) suben el brillo.",
    "3. **Cuando hay voz, cuenta una historia real — nunca grita ofertas:**",
    "   - *Zara Home (67 BPM):* Presentación íntima de persona real (*'My name is Max...'*).",
    "   - *Jaipur Rugs (80 BPM):* Manifiesto de oficio (*'The industry often looked at the artisan...'*).",
    "   - *Ruggable (80–133 BPM):* Dolor real del comprador en los primeros 1.5s (*'I never wanted to commit to a rug for my entry for obvious reasons...'*).",
    "4. **CERO abuso de SFX whoosh:** Ninguna marca élite mete whooshes en cada corte. La música y la disolvencia lenta (`0.75–0.85s`) hacen todo el trabajo.",
    "",
    "## Tabla Forense Completa (18 Reels)",
    "",
    "| Marca / Reel | Dur | Planos (s/corte) | Modo de Audio | BPM~ | Timbre (Hz) | Voz % | Inicio de Guion Real |",
    "| :--- | :---: | :---: | :--- | :---: | :---: | :---: | :--- |",
]
for r in FORENSICS:
    if "audio_forensics" in r:
        continue
    tr = (r.get("transcript_preview") or "—").replace("|", "/").replace("\n", " ")[:95]
    f_lines.append(
        f"| `{r['key']}` | {r['duration']}s | {r['num_shots']} ({r['avg_shot_sec']}s) | {r['audio_mode']} | {r['est_bpm']} | {r['brightness_hz']}Hz ({r['timbre_profile'].split('/')[0]}) | {r['speech_pct']}% | {tr} |"
    )
(SKILL_REF / "forensic_audio_music_analysis.md").write_text("\n".join(f_lines), encoding="utf-8")

# 2) music_library_index.md (All 59 installed tracks)
m_lines = [
    f"# Biblioteca Musical Instalada de Anatolia Concept ({len(MUSIC_CAT['tracks'])} Canciones Libres de Derechos)",
    "",
    "Ubicación en disco: `c:\\Users\\alios\\Downloads\\anatolia_video_factory\\music_library\\`",
    "Cada pista ya tiene medido su **BPM aproximado**, **energía** y **`best_start_sec`** (el segundo exacto donde la música ya está armada y lista para un comercial de 20–30s).",
    "",
]
for pl in MUSIC_CAT["playlists"]:
    trks = [t for t in MUSIC_CAT["tracks"] if t["playlist_id"] == pl["id"]]
    m_lines.extend([
        f"## {pl['name']} (`{pl['id']}` — {len(trks)} pistas)",
        f"- **Marcas referentes:** {pl['brands_ref']}",
        f"- **Cuándo usarla:** {pl['use_for']}",
        "",
        "| # | Archivo (`.mp3`) | Dur | BPM~ | Mejor Inicio | Energía |",
        "| :-: | :--- | :---: | :---: | :---: | :--- |",
    ])
    for i, t in enumerate(trks, 1):
        fname = Path(t["file_path"]).name
        m_lines.append(f"| {i} | `{fname}` | {t['duration']}s | {t['est_bpm']} | `{t['best_start_sec']}s` | {t['mood_energy']} |")
    m_lines.append("")
(SKILL_REF / "music_library_index.md").write_text("\n".join(m_lines), encoding="utf-8")

# 3) Update SKILL.md with the strict Anti-Chaos / Slow 3-Act Cinema Law
skill_path = SKILL_DIR / "SKILL.md"
skill_txt = skill_path.read_text(encoding="utf-8")
cinema_law = """
---

## LEY ANTI-CAOS Y CINE PAUSADO (Obligatoria Para Todo Video de Anatolia)

Aprendizaje crítico validado directamente con el usuario: **un video rápido con cortes cada 2s y SFX constantes se siente barato, confuso y sin sentido.** Todo agente editor/director DEBE cumplir estas 6 reglas:

1. **SOLO TOMAS LARGAS CONTINUAS SIN CORTES INTERNOS:** Selecciona clips exclusivamente de `c:\\Users\\alios\\Downloads\\anatolia_video_factory\\analysis\\unbroken_long_shots.json` (201 tomas largas verificadas con `scdet`, 4.0s–24.0s sin cortes internos ocultos).
2. **RITMO RESPIRABLE (`5.0s–7.5s` POR ACTO EN LUJO):** Un comercial de 18–24s lleva **3 actos coherentes** (máx. 4) del **MISMO universo visual/paleta**. Nunca mezcles 6 habitaciones inconexas en 15 segundos.
3. **NARRATIVA REAL EN 3 ACTOS:**
   - **Respiro inicial (`0.0s–1.1s`):** 100% imagen limpia + entrada suave de música (el texto NO entra en el segundo 0).
   - **Acto I -> Acto II -> Acto III:** 1 frase corta y clara por escena (5–8 palabras máx.) en el tercio inferior con degradado suave (`y=1100..1920`), dejando el 60% superior donde brilla la alfombra 100% limpio.
   - **Cierre sereno (`últimos 3.4s`):** Disolvencia suave hacia la firma `ANATOLIA CONCEPT` + ciudades mientras la música hace fade-out orgánico (`2.6s`).
4. **MÚSICA REAL SIEMPRE (59 PISTAS INSTALADAS):** Elige siempre una pista real de `references/music_library_index.md` (`music_library/`), arrancando en su `best_start_sec`, con timbre cálido (`< 1,650 Hz`) para piezas de lujo. **PROHIBIDO saturar con whooshes en cada corte.**
5. **USA `cinema_director_renderer.py` PARA COMERCIALES:** Renderiza historias de 3 actos con `py -3.14 "c:\\Users\\alios\\Downloads\\anatolia_video_factory\\scripts\\cinema_director_renderer.py" --story <story.json>`.

### Nuevos Archivos Forenses y Musicales en este Skill
- `references/forensic_audio_music_analysis.md` — Análisis forense de audio/BPM/timbre/guiones de los 18 Reels mundiales.
- `references/music_library_index.md` — Catálogo completo de las **59 canciones libres de derechos instaladas** en 6 playlists.
- `c:\\Users\\alios\\Downloads\\anatolia_video_factory\\analysis\\unbroken_long_shots.json` — 201 tomas largas continuas anti-strobe.
- `c:\\Users\\alios\\Downloads\\anatolia_video_factory\\cinema_stories\\` — Ejemplos de guiones JSON de 3 actos listos para clonar.
"""
if "LEY ANTI-CAOS Y CINE PAUSADO" not in skill_txt:
    skill_path.write_text(skill_txt.rstrip() + "\n" + cinema_law, encoding="utf-8")

# 4) Inject Playable 59-Track Music Jukebox + Forensic Audio Summary into reference_board.html!
board_path = REF_DIR / "reference_board.html"
board_html = board_path.read_text(encoding="utf-8")
if 'id="musica"' not in board_html:
    # Add nav link
    board_html = board_html.replace(
        '<a href="#marcas">5. 11 Marcas ADN</a>',
        '<a href="#marcas">5. 11 Marcas ADN</a>\n    <a href="#musica">6. 59 Músicas (Jukebox)</a>',
    )
    music_json = json.dumps(MUSIC_CAT, ensure_ascii=False)
    jukebox_section = f"""
  <h2 id="musica">6. Biblioteca Musical Instalada ({len(MUSIC_CAT['tracks'])} Canciones en 6 Playlists — Escuchar en Vivo)</h2>
  <div style="margin-bottom:14px;display:flex;gap:10px;flex-wrap:wrap;align-items:center;">
    <select id="fPl" style="background:#15171f;color:#eef0f6;border:1px solid #262936;padding:8px 12px;border-radius:8px;font-size:13px;">
      <option value="">Todas las playlists ({len(MUSIC_CAT['tracks'])} pistas)</option>
    </select>
    <span id="plDesc" style="color:#9aa0b4;font-size:13px;"></span>
  </div>
  <div class="sfx-grid" id="musicGrid"></div>
"""
    board_html = board_html.replace('<div class="brand-grid" id="brands"></div>', '<div class="brand-grid" id="brands"></div>\n' + jukebox_section)
    jukebox_js = f"""
const MUSIC = {music_json};
const plSel = document.getElementById('fPl');
const plDesc = document.getElementById('plDesc');
const mGrid = document.getElementById('musicGrid');
MUSIC.playlists.forEach(p => plSel.innerHTML += `<option value="${{p.id}}">${{p.name}} (${{p.brands_ref}})</option>`);
function renderMusic() {{
  const pid = plSel.value;
  const pObj = MUSIC.playlists.find(p => p.id === pid);
  plDesc.textContent = pObj ? pObj.use_for : 'Selecciona una playlist según el estilo visual del comercial.';
  const list = MUSIC.tracks.filter(t => !pid || t.playlist_id === pid);
  mGrid.innerHTML = list.map(t => `
    <div class="sfx-card">
      <div style="display:flex;justify-content:space-between;gap:6px;align-items:center;">
        <b style="font-size:12.5px;color:#fff;">${{t.title.slice(0,58)}}</b>
        <span class="pill">BPM~${{t.est_bpm}}</span>
      </div>
      <div style="font-size:11.5px;color:#9aa0b4;">${{t.playlist_name}} &middot; ${{t.duration}}s &middot; mejor inicio: <b style="color:#d4af68;">${{t.best_start_sec}}s</b> &middot; ${{t.mood_energy}}</div>
      <audio controls preload="none" src="../music_library/${{t.rel_path}}"></audio>
    </div>
  `).join('');
}}
plSel.onchange = renderMusic;
renderMusic();
</script>"""
    board_html = board_html.replace("</script>", jukebox_js)
    board_path.write_text(board_html, encoding="utf-8")

print("=== FINALIZED FORENSIC AUDIO BIBLE, 59-TRACK MUSIC INDEX, SKILL & JUKEBOX BOARD ===")
