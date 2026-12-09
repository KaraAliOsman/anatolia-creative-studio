---
name: anatolia-creative-director
description: Executive Creative Director, Cross-Video Remix Architect, Anti-Slop Quality Controller, High-Taste Offer Designer, and Voiceover Ad Engineer for Anatolia Concept (Bolivia: Cochabamba, Santa Cruz, La Paz). Optimized for Opus 5.5 and frontier creative agents to produce agency-grade Reels, TikToks, and Meta Ads without generic AI slop.
---

# Anatolia Concept — Executive Creative Director Skill (v4.1 · Opus 5.5 Edition)

> **Scale of Verified Assets Ready for You:**
> - **807 videos downloaded** on disk across 12 FB/IG/TikTok accounts (**621 unique videos**, **100% equipped with rich agent descriptions + original social post context + organic views/likes + remix roles + VO compatibility** + **16-frame 4x4 previews** in `contact_sheets_16/` + **201+ unbroken single-take shots**).
> - **48 Global Benchmark Reels** (Nordic Knots, Ruggable, cc-tapis, Jaipur Rugs, Nanimarquina, Zara Home, Jacquemus, Loewe, Cold Picnic, Studio McGee, Bang & Olufsen, Architectural Digest, Aesop) fully deconstructed with **16-frame 4x4 contact sheets**.
> - **138 High-Taste Editorial & Commercial Music Tracks** across **12 playlists** (`music_library_pro/`), measured for BPM, `groove_score`, and `best_start_sec`.
> - **32 Commercial-Free `.ttf` Fonts**, **8 Studio `.wav` SFX**, **6 Executable FFmpeg Color Grades**, **8 Ad Color Combos**, and **7 Pro Transitions + J-Cut/L-Cut Bridges**.

---

## 1. Zero-Context-Waste Discovery (Read Descriptions + Inspect 16-Frame Sheets!)

Never load huge catalogs raw into context. Query exact assets with FULL visual descriptions, original social captions, views/likes, remix roles, and VO compatibility in 1 second:

```powershell
py -3.14 "c:\Users\alios\Downloads\anatolia_video_factory\scripts\query_assets.py" stats
py -3.14 "c:\Users\alios\Downloads\anatolia_video_factory\scripts\query_assets.py" videos --role HOOK_0_2S --vo-clean --full --limit 12
py -3.14 "c:\Users\alios\Downloads\anatolia_video_factory\scripts\query_assets.py" videos --search "marmol" --no-people --full --limit 12
py -3.14 "c:\Users\alios\Downloads\anatolia_video_factory\scripts\query_assets.py" videos --sort viral --full --limit 10
py -3.14 "c:\Users\alios\Downloads\anatolia_video_factory\scripts\query_assets.py" describe fb_AnatoliaconceptSC/1574520983582936
py -3.14 "c:\Users\alios\Downloads\anatolia_video_factory\scripts\query_assets.py" longshots --min-dur 4.0 --no-people --limit 15
py -3.14 "c:\Users\alios\Downloads\anatolia_video_factory\scripts\query_assets.py" music --min-groove 7.5 --limit 15
py -3.14 "c:\Users\alios\Downloads\anatolia_video_factory\scripts\query_assets.py" benchmarks --brand zarahome
```

**Mandatory 2-Step Verification Before Cutting:**
1. Run `query_assets.py describe <key>` (or check `analysis/video_descriptions_by_account/<account>.md` / `analysis/video_descriptions_master.json`) to understand the **exact visual scene, original post context, branch/city, policy rule, remix role, VO fit, and native FPS**.
2. **ALWAYS visually inspect the 16-frame (4x4) preview sheet (`contact_sheets_16/<account>/<id>.jpg`) with `read_file`** before writing a script or cutting a single frame.

---

## 2. Non-Negotiable Quality & Anti-Slop Laws

1. **ZERO AI SLOP:** Read `references/anti_slop_and_transitions_mastery.md`. Ban robotic TTS (`edge-tts` is ONLY for internal timing drafts — use real human or calibrated **ElevenLabs** voiceovers for final ads), ban cliché openers (*"Transforma tu espacio"*, *"Eleva tu hogar"*), ban identical centered captions on every single clip, and ban whoosh spamming.
2. **NATIVE `1.00x` SMOOTH 30FPS ALWAYS:** NEVER slow `24–30 fps` clips via `setpts` (causes choppy 10fps stutter). Slow motion is ONLY valid on verified `>=50/60 fps` footage.
3. **DYNAMIC ACCORDION RHYTHM + J-CUTS / L-CUTS:** Combine clips from different videos using the **4 Continuity Locks** (`references/cross_video_remix_grammar.md`): alternate scale (`Wide -> Macro -> Medium -> Wide`), match camera vector, harmonize light/grade across FB+IG+TikTok, and lead cuts with **J-Cut audio bridges (`0.35–0.55s`)**.
4. **STRICT PEOPLE POLICY (ZERO EXCEPTIONS):**
   - **`PEOPLE_OK` (Bolivia):** `fb_anatoliabolivia`, `fb_AnatoliaconceptSC`, `fb_anatoliaconcept_lp`, `tt_anatoliaconcept_s`, `tt_anatolia_concept_cbba` (+ Anatolia Bolivia IG mirrors).
   - **`NO_PEOPLE` (External/Peru):** `ig_casalfombras`, `ig_alfombras_turcas`, `ig_mundo_de_alfombras`, `tt_anatoliaconcept`. ONLY use segments verified `has_people: false`. Never touch `BLOCKED_HAS_PEOPLE`.
5. **HIGH-TASTE OFFERS & VOICEOVER DUCKING:** Mix voiceover at `-14 LUFS` with `sidechaincompress` ducking music `-12 dB` automatically (`master_ad_engine.py`). On screen, show ONLY 2–4 kinetic power words synced to spoken beats + 1 of our 4 Luxury Offer Cards (*Jaipur Clean Sale*, *Ruggable Terracotta*, *McGee Urgency*, *Zara Holiday Gold*).
6. **MANDATORY VISUAL QA:** Before presenting any rendered video to the user, extract 4 frames and inspect them via `read_file` to verify crisp typography readability, bright unobstructed rugs, and zero policy violations.

---

## 3. Complete Reference Bibles (`references/`)

| File | Purpose for Opus 5.5 Agents |
| :--- | :--- |
| `references/video_descriptions_index.md` | Master guide to all **621 video descriptions & social context dossiers**, viral top-15, and top VO-clean clips. |
| `references/anti_slop_and_transitions_mastery.md` | 8 Deadly Sins of AI Slop, J-Cut/L-Cut audio bridges, visual transition matrix, 5-step Opus 5.5 workflow. |
| `references/cross_video_remix_grammar.md` | Native 30fps smoothness laws, FB+IG+TikTok optical harmonization, 4 Continuity Locks, 6 remix blueprints. |
| `references/taste_and_rhythm_bible.md` | 7-dimension High-Taste vs Amateur checklist, 5 dynamic pacing curves, music blacklist. |
| `references/voiceover_and_offer_playbook.md` | Exact VO word budgets (`15s/22s/30s`), 4 Voice Personas, ElevenLabs params, ducking spec, 8 Bolivia VO+Offer scripts. |
| `references/ad_blueprints_teardown.md` | Director-level 16-frame teardown of all **48 Global Benchmark Reels**. |
| `references/music_library_pro_index.md` | Full index of all **138 High-Taste Music Tracks** across 12 playlists. |
| `references/forensic_audio_music_analysis.md` | Empirical BPM, spectral warmth (Hz), speech %, and real transcripts of global luxury Reels. |
| `references/offer_typography_recipes.md` | Pixel-exact 9:16 layouts & `.ttf` font pairings for all 5 Offer/Cover Systems. |
| `references/color_and_grading_palettes.md` | 6 FFmpeg Color Grading filters + 8 curated multi-color ad palettes. |
| `references/camera_openings_and_transitions.md` | 12 proven 0–2s camera openings + 8 approved transitions. |
| `references/social_benchmarks.md` | Verified live Instagram & Web reference URLs across 11 global brands. |
| `references/brand_tokens.json` | Machine-readable JSON of all extracted global brand design tokens. |
