# Anatolia Creative Studio v4.0 — Opus 5.5 Production Hub

Sistema profesional de dirección creativa, referencias mundiales, activos tipográficos/sonoros y automatización de video para **Anatolia Concept (Bolivia)**.

- **Portal Live (GitHub Pages):** protegido con clave simple `1410` (`docs/index.html`).
- **Skill Maestro para Agentes (Opus 5.5 / Antigravity):** [`skill/anatolia-creative-director/SKILL.md`](skill/anatolia-creative-director/SKILL.md)
- **Activos incluidos en este repositorio:**
  - **48 Reels Mundiales** deconstruidos plano a plano con vistas previas de **16 fotogramas (4x4)**.
  - **607 videos únicos analizados** con sus vistas previas 4x4, políticas de personas y segmentos limpios.
  - **Catálogo completo de 138 canciones PRO** en **12 playlists** (archivos `.mp3` locales instalados con `scripts/taste_music_installer.py` + `scripts/music_library_v2_expand.py`).
  - **32 fuentes `.ttf` comerciales libres** + **8 SFX `.wav` de estudio** + **6 Color Grades FFmpeg** + **7 Transiciones y Puentes J-Cut/L-Cut**.
  - **Suite completa de automatización (`scripts/`)**: `query_assets.py`, `master_ad_engine.py`, `bulk_downloader.py`, `extract_frames_16.py`, `taste_music_installer.py`, `analyze_workflow.py`.

## Descargar el 100% de los Videos (.mp4) y Música (.mp3) desde GitHub

Todos los archivos pesados (**1,088 videos `.mp4` propios**, **48 Reels mundiales `.mp4`**, **179 pistas `.mp3` PRO**, y **1,088 hojas de 16 fotogramas**) están empaquetados y listos en [**GitHub Releases (`v1.0-assets`)**](https://github.com/KaraAliOsman/anatolia-creative-studio/releases/tag/v1.0-assets).

### Instalación completa en 1 comando (Windows PowerShell)
```powershell
git clone https://github.com/KaraAliOsman/anatolia-creative-studio.git
cd anatolia-creative-studio
.\download_all_assets.ps1 -InstallSkill
```
- Solo música + 48 Reels + análisis: `.\download_all_assets.ps1 -OnlyCore`
- Solo cuentas oficiales Bolivia + música + análisis: `.\download_all_assets.ps1 -OnlyBolivia`
- Mac / Linux: `./download_all_assets.sh`
