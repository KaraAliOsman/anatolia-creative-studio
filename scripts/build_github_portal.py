#!/usr/bin/env python3
r"""
Builds the complete, self-contained, PIN-1410-protected GitHub Pages Production Portal
+ Opus 5.5 Skill v4.0 repository at `c:\Users\alios\Downloads\anatolia-creative-studio\`.

What goes into the GitHub repo (lightweight ~45-65 MB, ZERO multi-GB raw .mp4/.mp3 files):
  - `docs/index.html`         -> LIVE GitHub Pages Production Hub protected by simple PIN `1410`
  - `docs/assets/fonts/`      -> All 32 commercial-free `.ttf` benchmark fonts (live previewed!)
  - `docs/assets/sfx/`        -> All 8 studio `.wav` SFX (playable live in browser!)
  - `docs/assets/benchmarks/` -> All 48 high-density 16-frame (4x4) global benchmark Reel sheets
  - `docs/assets/sheets/`     -> Compact 16-frame (4x4) previews of top analyzed unique Anatolia videos
  - `docs/data/`              -> Clean JSON datasets for the portal & remote Opus 5.5 agents
  - `skill/anatolia-creative-director/` -> Complete Opus 5.5 Skill v4.0 (SKILL.md + all 12 reference bibles)
  - `scripts/`                -> All reusable automation scripts (bulk_downloader, extract_frames_16,
                                 taste_music_installer, query_assets, master_ad_engine, etc.)
  - `presets/`                -> Executable color_grades.json + transitions_and_motion.json
  - `README.md`               -> Executive setup guide for Opus 5.5 agents
"""

import json
import shutil
from pathlib import Path
from PIL import Image

SRC = Path(r"c:\Users\alios\Downloads\anatolia_video_factory")
REPO = Path(r"c:\Users\alios\Downloads\anatolia-creative-studio")
DOCS = REPO / "docs"
ASSETS = DOCS / "assets"
GLOBAL_SKILL = Path(r"C:\Users\alios\.agents\skills\anatolia-creative-director")


def copy_compressed_jpg(src_jpg: Path, dst_jpg: Path, max_w: int = 760, quality: int = 68):
    dst_jpg.parent.mkdir(parents=True, exist_ok=True)
    if dst_jpg.exists() and dst_jpg.stat().st_size > 4000:
        return
    try:
        with Image.open(src_jpg) as im:
            w, h = im.size
            if w > max_w:
                nh = int(round(h * (max_w / w)))
                im = im.resize((max_w, nh), Image.Resampling.LANCZOS)
            im.convert("RGB").save(dst_jpg, "JPEG", quality=quality, optimize=True)
    except Exception:
        shutil.copy2(src_jpg, dst_jpg)


def update_skill_v4():
    skill_dir = SRC / "agent_skill" / "anatolia-creative-director"
    ref_dir = skill_dir / "references"

    # Rebuild music_library_pro_index.md with ALL 138+ tracks across 12 playlists!
    mus = json.loads((SRC / "music_library_pro" / "music_catalog.json").read_text(encoding="utf-8"))
    ml = [
        f"# Biblioteca Musical PRO de Alto Taste ({len(mus['tracks'])} Canciones en {len(mus['playlists'])} Playlists)",
        "",
        "Ubicación local: `c:\\Users\\alios\\Downloads\\anatolia_video_factory\\music_library_pro\\`",
        "Consulta rápida para Opus 5.5: `py -3.14 scripts/query_assets.py music --min-groove 7.5`",
        "",
    ]
    for pl in mus["playlists"]:
        trks = [t for t in mus["tracks"] if t["playlist_id"] == pl["id"]]
        ml.extend([
            f"## {pl['name']} (`{pl['id']}` — {len(trks)} pistas)",
            f"- **Marcas referentes:** {pl['brands_ref']} | **Voz en off:** {pl.get('voiceover_fit','')}",
            f"- **Uso ideal:** {pl['use_for']}",
            "",
            "| # | Archivo (`.mp3`) | Dur | BPM~ | Groove | Mejor Inicio | Energía |",
            "| :-: | :--- | :---: | :---: | :---: | :---: | :--- |",
        ])
        for i, t in enumerate(trks, 1):
            ml.append(f"| {i} | `{Path(t['file_path']).name}` | {t['duration']}s | {t['est_bpm']} | {t['groove_score']}/10 | `{t['best_start_sec']}s` | {t['mood_energy']} |")
        ml.append("")
    (ref_dir / "music_library_pro_index.md").write_text("\n".join(ml), encoding="utf-8")

    # Write definitive Opus 5.5 SKILL.md v4.0!
    cat = json.loads((SRC / "analysis" / "catalog.json").read_text(encoding="utf-8"))
    inv = json.loads((SRC / "inventory.json").read_text(encoding="utf-8"))
    bm = json.loads((SRC / "brand_references" / "benchmark_teardowns.json").read_text(encoding="utf-8"))
    uniq_cat = [x for x in cat if not x.get("duplicate_of")]

    skill_v5 = f"""---
name: anatolia-creative-director
description: Creative Director asset index, brand boundaries, and HyperFrames production toolkit for Anatolia Concept (Bolivia: Cochabamba, Santa Cruz, La Paz). Designed for frontier models (Opus 5.5+) with maximum creative freedom, originality, and zero rigid templates.
---

# Anatolia Concept — Creative Studio (v5.1 · High-Agency + HyperFrames)

You have **full creative freedom** as Executive Creative Director and Film Editor for **Anatolia Concept** (luxury Turkish & Persian rugs in Bolivia: Cochabamba, Santa Cruz, La Paz).

**Creative Ethos:** Never force a campaign into a template, checklist, or recycled formula. Treat every Reel, TikTok, or Meta Ad as an original piece of craft — invent fresh visual narratives, unexpected hooks, cross-video remixes, bespoke typography, original pacing, sound design, and color moods tailored to the exact rug, city, and offer. Everything in `references/` is **optional inspiration**, never a cage.

**Primary Video & Motion Engine (`hyperframes`):** From now on, build, animate, preview, and render all videos using the **`hyperframes` skill** (`~\\.agents\\skills\\hyperframes\\SKILL.md` · HTML/CSS/GSAP frame-accurate rendering via `node C:/Users/alios/.agents/skills/hyperframes/scripts/plugin-cli.mjs <command>` or `npx hyperframes <command>`). Always read the `hyperframes` skill contract first (`check --json`, `snapshot --review`, `preview --background`, `render`), use `media-treatment` for grades/vignettes on footage, keep copy/colors/media editable via `data-var-*`, and pair with FFmpeg only for raw clip prep/audio mastering when needed.

---

## 1. The Only 3 Hard Boundaries

1. **People & Origin Policy (Strict):**
   - **Bolivia (people allowed):** `fb_anatoliabolivia`, `fb_AnatoliaconceptSC`, `fb_anatoliaconcept_lp`, `tt_anatoliaconcept_s`, `tt_anatolia_concept_cbba` (+ Bolivia IG mirrors).
   - **External / Lima-Perú (ZERO people, ZERO Peru addresses/logos):** `ig_casalfombras`, `ig_alfombras_turcas`, `ig_mundo_de_alfombras`, `tt_anatoliaconcept`. Use only segments verified clean (`has_people: false`); never use `BLOCKED_HAS_PEOPLE`.
2. **Real Craft & Motion Physics:**
   - Keep `24–30 fps` clips at native `1.00x` speed (slowing them causes choppy stutter; slow-motion only works cleanly on `>=50/60 fps` clips).
   - Never ship robotic TTS (`edge-tts`) in final ads; use real human or high-quality **ElevenLabs** voiceovers (local samples in `c:\\Users\\alios\\Downloads\\ElevenLabs_*.mp3`) with clean music ducking.
3. **See What You Cut:**
   - Visually inspect each clip's **16-frame (4×4) preview** (`contact_sheets_16/<account>/<id>.jpg`) before editing, and visually verify rendered frames (`hyperframes snapshot --review`) before delivering.

---

## 2. Official Bolivia Showrooms (Factual Reference)

- **Cochabamba:** Av. América 345, entre Av. Santa Cruz y Gualberto Villarroel · WhatsApp `+591 714 88489`
- **Santa Cruz:** Av. San Martín 1545, Equipetrol Norte · WhatsApp `+591 649 75712`
- **La Paz:** Calle 10 de Calacoto, esquina Av. Sánchez Bustamante · WhatsApp `+591 680 69155`
- **Envíos:** Envíos a toda Bolivia.

---

## 3. Raw Asset Library & Fast Discovery

Root workspace: `c:\\Users\\alios\\Downloads\\anatolia_video_factory\\`

- **{len(inv)} downloaded `.mp4` videos** across 12 FB/IG/TikTok accounts -> **{len(uniq_cat)} unique videos** with factual descriptions, original social post captions, organic views/likes, timestamps, and **16-frame (4×4) previews** (`contact_sheets_16/`).
- **201 unbroken single-take shots (`>=3.8s`)** verified free of hidden internal cuts (`analysis/unbroken_long_shots.json`).
- **{len(mus['tracks'])} instrumental `.mp3` tracks** across **{len(mus['playlists'])} playlists** (`music_library_pro/`), with measured BPM, groove score, and drop timestamps.
- **{len(bm)} global luxury benchmark Reels** (Nordic Knots, Ruggable, cc-tapis, Jaipur Rugs, Nanimarquina, Zara Home, Jacquemus, Loewe, Cold Picnic, Studio McGee, Bang & Olufsen, AD, Aesop) with 16-frame sheets (`brand_references/benchmark_sheets_16/`).
- **Fonts & Audio:** 32 commercial-free `.ttf` fonts (`brand_references/fonts/`), `Clash Display` / `Satoshi` / `Inter Tight` `.woff2` (`engine/assets/fonts/`), and 8 studio `.wav` SFX (`brand_references/sfx/`).
- **Existing HyperFrames Project Root:** `c:\\Users\\alios\\Downloads\\anatolia_video_factory\\engine\\` (contains `hyperframes.json` and `engine.py` as reference; create fresh HyperFrames compositions whenever a campaign calls for original motion design).

### Fast CLI Queries (inspect without bloating context)

```powershell
py -3.14 "c:\\Users\\alios\\Downloads\\anatolia_video_factory\\scripts\\query_assets.py" stats
py -3.14 "c:\\Users\\alios\\Downloads\\anatolia_video_factory\\scripts\\query_assets.py" videos --search "marmol" --no-people --full --limit 12
py -3.14 "c:\\Users\\alios\\Downloads\\anatolia_video_factory\\scripts\\query_assets.py" videos --sort viral --full --limit 10
py -3.14 "c:\\Users\\alios\\Downloads\\anatolia_video_factory\\scripts\\query_assets.py" describe fb_AnatoliaconceptSC/1574520983582936
py -3.14 "c:\\Users\\alios\\Downloads\\anatolia_video_factory\\scripts\\query_assets.py" longshots --min-dur 4.0 --no-people --limit 15
py -3.14 "c:\\Users\\alios\\Downloads\\anatolia_video_factory\\scripts\\query_assets.py" music --min-groove 7.0 --limit 15
py -3.14 "c:\\Users\\alios\\Downloads\\anatolia_video_factory\\scripts\\query_assets.py" benchmarks --brand zarahome
```

Full factual video dossiers are also browsable in `analysis/video_descriptions_master.json` and `analysis/video_descriptions_by_account/<account>.md`.

---

## 4. Optional Inspiration Archive (`references/`)

Browse selectively only when you want raw inspiration, font metrics, brand color tokens, or study notes — never treat these as mandatory rules:

- **Catalogs & Indexes:** `video_descriptions_index.md`, `music_library_pro_index.md`, `brand_tokens.json`, `social_benchmarks.md`.
- **Global Study & Inspiration:** `ad_blueprints_teardown.md` (48 global Reels), `forensic_audio_music_analysis.md`, `offer_typography_recipes.md`, `color_and_grading_palettes.md`, `camera_openings_and_transitions.md`.
- **Creative Notes (use or break freely):** `anti_slop_and_transitions_mastery.md`, `cross_video_remix_grammar.md`, `taste_and_rhythm_bible.md`, `voiceover_and_offer_playbook.md`.
"""
    (skill_dir / "SKILL.md").write_text(skill_v5, encoding="utf-8")

    # Sync globally to BOTH .agents/skills AND .claude/skills
    for target_skill in [GLOBAL_SKILL, Path(r"C:\Users\alios\.claude\skills\anatolia-creative-director")]:
        if target_skill.parent.exists():
            if target_skill.exists():
                shutil.rmtree(target_skill)
            shutil.copytree(skill_dir, target_skill)
            print(f"[SKILL v5.1 HYPERFRAMES SYNCED] -> {target_skill}")


def build_repo():
    REPO.mkdir(parents=True, exist_ok=True)
    DOCS.mkdir(parents=True, exist_ok=True)
    (ASSETS / "fonts").mkdir(parents=True, exist_ok=True)
    (ASSETS / "sfx").mkdir(parents=True, exist_ok=True)
    (ASSETS / "benchmarks").mkdir(parents=True, exist_ok=True)
    (ASSETS / "sheets").mkdir(parents=True, exist_ok=True)
    (DOCS / "data").mkdir(parents=True, exist_ok=True)

    # 1) Copy Skill v4.0, Scripts, Presets, Recipes, Fonts, SFX
    for sub_src, sub_dst in [
        (SRC / "agent_skill" / "anatolia-creative-director", REPO / "skill" / "anatolia-creative-director"),
        (SRC / "scripts", REPO / "scripts"),
        (SRC / "brand_references" / "presets", REPO / "presets"),
        (SRC / "recipes", REPO / "recipes"),
        (SRC / "brand_references" / "fonts", ASSETS / "fonts"),
        (SRC / "brand_references" / "sfx", ASSETS / "sfx"),
        (SRC / "analysis" / "video_descriptions_by_account", REPO / "catalog" / "video_descriptions_by_account"),
    ]:
        if sub_dst.exists():
            shutil.rmtree(sub_dst)
        if sub_src.exists():
            shutil.copytree(sub_src, sub_dst)

    # 2) Copy ALL 48 Global Benchmark 16-frame contact sheets (compressed clean ~70KB each)
    bm_list = json.loads((SRC / "brand_references" / "benchmark_teardowns.json").read_text(encoding="utf-8"))
    bm_web = []
    for t in bm_list:
        sp = Path(t["sheet_path"])
        rel = f"assets/benchmarks/{sp.name}"
        if sp.exists():
            copy_compressed_jpg(sp, DOCS / rel, max_w=760, quality=70)
        bm_web.append({
            "key": t["key"], "brand": t["brand"], "url": t["url"],
            "archetype": t["ad_archetype"], "dur": t["duration"],
            "shots": t["num_shots"], "avg": t["avg_shot_sec"],
            "opening": t["camera_opening_0_2s"],
            "moves": t.get("camera_movements") or [],
            "trans": t.get("transitions_detected") or [],
            "grade": t["lighting_and_color_grade"],
            "text": t["text_and_offer_design"],
            "why": t["why_it_works"],
            "adapt": t["anatolia_adaptation_recipe"],
            "sheet": rel,
        })

    # 3) Copy compact 16-frame (4x4) previews for ALL unique analyzed videos (keeps repo ~45-60MB total!)
    cat = json.loads((SRC / "analysis" / "catalog.json").read_text(encoding="utf-8"))
    inv = json.loads((SRC / "inventory.json").read_text(encoding="utf-8"))
    inv_by_key = {x["key"]: x for x in inv}
    uniq_cat = [x for x in cat if not x.get("duplicate_of")]

    vid_web = []
    for it in uniq_cat:
        # Prefer new 16-frame 4x4 sheet if generated, fallback to 9-frame sheet
        s16 = SRC / "contact_sheets_16" / it["account"] / f"{it['id']}.jpg"
        src_sheet = s16 if s16.exists() else Path(it["sheet_path"])
        rel = f"assets/sheets/{it['account']}__{it['id']}.jpg"
        if src_sheet.exists():
            copy_compressed_jpg(src_sheet, DOCS / rel, max_w=700, quality=64)
        safe_segs = [s for s in (it.get("usable_segments") or []) if it["people_allowed"] or not s.get("has_people")]
        sc = it.get("social_context") or {}
        vid_web.append({
            "key": it["key"], "acc": it["account"], "pol": it["policy_status"],
            "cat": it["primary_category"], "q": it.get("visual_quality", 0), "h": it.get("hook_potential", 0),
            "dur": it.get("duration", 0), "fps": round(float(it.get("fps") or 30.0), 1),
            "res": f"{it.get('width',0)}x{it.get('height',0)}", "slowmo": bool(it.get("slowmo_allowed")),
            "txt": bool(it.get("burned_in_text")),
            "styles": it.get("rug_styles") or [], "colors": it.get("dominant_colors") or [],
            "motion": it.get("camera_motion", ""), "sum": it.get("summary_es", ""),
            "desc": it.get("agent_description", ""),
            "cap": sc.get("caption_clean", ""), "url": sc.get("webpage_url", ""),
            "date": sc.get("upload_date", ""), "views": sc.get("view_count", 0),
            "likes": sc.get("like_count", 0), "city": sc.get("branch_city", ""),
            "roles": it.get("remix_roles") or [], "uses": it.get("campaign_uses") or [],
            "topics": it.get("topic_tags") or [], "vofit": it.get("voiceover_fit", ""),
            "osafe": bool(it.get("offer_overlay_safe")),
            "pl": it.get("recommended_playlists") or [], "grade": it.get("recommended_grade", ""),
            "ub": it.get("unbroken_shots") or [],
            "segs": safe_segs, "sheet": rel, "f16": s16.exists(),
        })

    # 4) Music catalog (138+ high-taste tracks across 12 playlists)
    mus = json.loads((SRC / "music_library_pro" / "music_catalog.json").read_text(encoding="utf-8"))
    mus_web = {
        "playlists": mus["playlists"],
        "tracks": [
            {
                "pl": t["playlist_id"], "pln": t["playlist_name"], "title": t["title"],
                "url": t["url"], "dur": t["duration"], "bpm": t.get("est_bpm", 100),
                "groove": t.get("groove_score", 5), "start": t.get("best_start_sec", 15),
                "energy": t.get("mood_energy", ""), "file": Path(t["file_path"]).name,
            }
            for t in mus["tracks"]
        ],
    }

    presets = json.loads((SRC / "brand_references" / "presets" / "color_grades.json").read_text(encoding="utf-8"))
    trans = json.loads((SRC / "brand_references" / "presets" / "transitions_and_motion.json").read_text(encoding="utf-8"))
    dna = json.loads((SRC / "brand_references" / "brand_dna_master.json").read_text(encoding="utf-8"))
    rel_manifest_path = SRC / "analysis" / "release_manifest.json"
    downloads = json.loads(rel_manifest_path.read_text(encoding="utf-8")) if rel_manifest_path.exists() else {"release_url": "https://github.com/KaraAliOsman/anatolia-creative-studio/releases/tag/v1.0-assets", "bundles": []}
    sfx_files = sorted(p.name for p in (ASSETS / "sfx").glob("*.wav"))
    skill_md = (REPO / "skill" / "anatolia-creative-director" / "SKILL.md").read_text(encoding="utf-8")
    vo_md = (REPO / "skill" / "anatolia-creative-director" / "references" / "voiceover_and_offer_playbook.md").read_text(encoding="utf-8")
    antislop_md = (REPO / "skill" / "anatolia-creative-director" / "references" / "anti_slop_and_transitions_mastery.md").read_text(encoding="utf-8")

    # Save clean data JSONs into docs/data/ so the portal loads asynchronously and fast!
    (DOCS / "data" / "videos.json").write_text(json.dumps(vid_web, ensure_ascii=False), encoding="utf-8")
    (DOCS / "data" / "benchmarks.json").write_text(json.dumps(bm_web, ensure_ascii=False), encoding="utf-8")
    (DOCS / "data" / "music.json").write_text(json.dumps(mus_web, ensure_ascii=False), encoding="utf-8")
    (DOCS / "data" / "presets.json").write_text(json.dumps({
        "grades": presets["color_grades"],
        "combos": presets["color_combinations_for_ads"],
        "transitions": trans,
        "brands": dna["brands"],
        "sfx": sfx_files,
        "downloads": downloads,
        "stats": {
            "total_disk_videos": len(inv),
            "unique_analyzed": len(vid_web),
            "benchmarks": len(bm_web),
            "music_tracks": len(mus_web["tracks"]),
            "music_playlists": len(mus_web["playlists"]),
            "fonts": len(list((ASSETS / "fonts").glob("*.ttf"))),
            "sfx": len(sfx_files),
        },
        "docs": {
            "skill_md": skill_md,
            "vo_md": vo_md,
            "antislop_md": antislop_md,
        },
    }, ensure_ascii=False), encoding="utf-8")

    # 5) Build luxury PIN-1410 Protected Single-Page Production Portal (`docs/index.html`)
    font_css = "".join(
        f"@font-face {{ font-family:'{f.stem}'; src:url('assets/fonts/{f.name}') format('truetype'); font-display:swap; }}"
        for f in sorted((ASSETS / "fonts").glob("*.ttf"))
    )

    index_html = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width,initial-scale=1" />
<title>Anatolia Creative Studio v4.0 — Opus 5.5 Production Hub</title>
<style>
  {font_css}
  :root {{ --bg:#0b0c10; --card:#14161e; --card2:#1a1d27; --border:#262a38; --text:#eef0f6; --muted:#9aa0b4; --gold:#d4af68; --terracotta:#934b32; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; font-family:'Inter-Regular',system-ui,sans-serif; background:var(--bg); color:var(--text); min-height:100vh; }}
  /* PIN Gate */
  #gate {{ position:fixed; inset:0; z-index:9999; background:radial-gradient(circle at 50% 35%, #1d1a16, #090a0d 80%); display:flex; align-items:center; justify-content:center; padding:24px; }}
  .gbox {{ width:100%; max-width:400px; background:rgba(20,22,30,.92); border:1px solid rgba(212,175,104,.35); padding:38px 32px; text-align:center; backdrop-filter:blur(12px); }}
  .gbox .ey {{ font-family:'Jost-Light',sans-serif; font-size:11px; letter-spacing:.32em; color:var(--gold); text-transform:uppercase; }}
  .gbox h1 {{ font-family:'CormorantGaramond-SemiBold',serif; font-size:38px; margin:10px 0 6px; color:#fff; font-weight:600; }}
  .gbox p {{ color:var(--muted); font-size:13px; margin:0 0 22px; }}
  .gbox input {{ width:100%; padding:14px; text-align:center; font-family:'SpaceMono-Bold',monospace; font-size:24px; letter-spacing:.45em; background:#0b0c10; color:#fff; border:1px solid var(--border); outline:none; margin-bottom:14px; }}
  .gbox input:focus {{ border-color:var(--gold); }}
  .gbox button {{ width:100%; padding:13px; background:var(--gold); color:#0b0c10; border:none; font-family:'Jost-SemiBold',sans-serif; font-size:13px; letter-spacing:.2em; text-transform:uppercase; cursor:pointer; }}
  .gbox button:hover {{ filter:brightness(1.08); }}
  .gerr {{ color:#f87171; font-size:12px; min-height:18px; margin-top:10px; }}
  /* App Shell */
  #app {{ display:none; max-width:1540px; margin:0 auto; padding:20px 24px 60px; }}
  header {{ display:flex; flex-wrap:wrap; justify-content:space-between; align-items:center; gap:14px; border-bottom:1px solid var(--border); padding-bottom:16px; margin-bottom:18px; }}
  .brand h1 {{ font-family:'CormorantGaramond-SemiBold',serif; font-size:34px; margin:0; color:var(--gold); }}
  .brand .sub {{ color:var(--muted); font-size:13px; margin-top:3px; }}
  .kpis {{ display:flex; flex-wrap:wrap; gap:10px; margin-bottom:18px; }}
  .kpi {{ background:var(--card); border:1px solid var(--border); padding:10px 16px; flex:1; min-width:150px; }}
  .kpi b {{ display:block; font-family:'Jost-SemiBold',sans-serif; font-size:24px; color:#fff; }}
  .kpi span {{ font-size:11.5px; color:var(--muted); text-transform:uppercase; letter-spacing:.08em; }}
  .tabs {{ display:flex; flex-wrap:wrap; gap:6px; position:sticky; top:0; z-index:30; background:rgba(11,12,16,.95); backdrop-filter:blur(10px); padding:10px 0; border-bottom:1px solid var(--border); margin-bottom:18px; }}
  .tab {{ background:var(--card); color:#cbd5e1; border:1px solid var(--border); padding:9px 15px; cursor:pointer; font-family:'Jost-Medium',sans-serif; font-size:12.5px; letter-spacing:.1em; text-transform:uppercase; }}
  .tab.active {{ background:var(--gold); color:#0b0c10; border-color:var(--gold); font-weight:700; }}
  .panel {{ display:none; }}
  .panel.active {{ display:block; }}
  .bar {{ display:flex; flex-wrap:wrap; gap:8px; background:var(--card); padding:12px; border:1px solid var(--border); margin-bottom:16px; align-items:center; }}
  select, input.flt {{ background:#0b0c10; color:#fff; border:1px solid var(--border); padding:8px 10px; font-size:13px; }}
  .grid {{ display:grid; grid-template-columns:repeat(auto-fill, minmax(370px, 1fr)); gap:16px; }}
  .grid-wide {{ display:grid; grid-template-columns:repeat(auto-fill, minmax(460px, 1fr)); gap:18px; }}
  .card {{ background:var(--card); border:1px solid var(--border); overflow:hidden; display:flex; flex-direction:column; }}
  .card img {{ width:100%; display:block; cursor:zoom-in; background:#000; }}
  .cbody {{ padding:13px; font-size:12.5px; display:flex; flex-direction:column; gap:7px; line-height:1.42; }}
  .tag {{ font-family:'SpaceMono-Regular',monospace; font-size:10.5px; background:#0d0f16; color:#a5b4fc; padding:3px 7px; display:inline-block; margin:2px 4px 2px 0; }}
  .b {{ padding:2px 8px; font-size:10.5px; font-weight:700; text-transform:uppercase; letter-spacing:.05em; display:inline-block; }}
  .b-full {{ background:#1d4ed8; color:#dbeafe; }}
  .b-clean {{ background:#15803d; color:#dcfce7; }}
  .b-trim {{ background:#a16207; color:#fef9c3; }}
  .b-block {{ background:#b91c1c; color:#fee2e2; }}
  .b-gold {{ background:#27241b; color:var(--gold); border:1px solid rgba(212,175,104,.35); }}
  .segs {{ background:#0b0c10; padding:8px; font-size:11.5px; color:#cbd5e1; border-left:2px solid var(--gold); }}
  .offer-grid {{ display:grid; grid-template-columns:repeat(auto-fit, minmax(260px, 1fr)); gap:14px; margin-bottom:24px; }}
  .offer-prev {{ height:245px; padding:18px; display:flex; flex-direction:column; justify-content:center; align-items:center; text-align:center; position:relative; }}
  .combo-bar {{ display:flex; height:50px; }}
  .combo-bar div {{ flex:1; display:flex; align-items:flex-end; justify-content:center; padding-bottom:4px; font-family:'SpaceMono-Regular',monospace; font-size:10px; text-shadow:0 1px 2px #000; }}
  pre.doc {{ background:#0d0f16; border:1px solid var(--border); padding:18px; overflow:auto; font-family:'SpaceMono-Regular',monospace; font-size:12px; line-height:1.55; color:#dce2f0; white-space:pre-wrap; max-height:72vh; }}
  a.lnk {{ color:var(--gold); text-decoration:none; font-weight:600; }}
  a.lnk:hover {{ text-decoration:underline; }}
  audio {{ width:100%; height:34px; }}
  .lockbtn {{ background:transparent; color:var(--muted); border:1px solid var(--border); padding:7px 12px; cursor:pointer; font-size:12px; }}
  .lockbtn:hover {{ color:#fff; border-color:var(--gold); }}
  /* Lightbox */
  #lb {{ position:fixed; inset:0; z-index:9998; background:rgba(0,0,0,.92); display:none; align-items:center; justify-content:center; padding:20px; cursor:zoom-out; }}
  #lb img {{ max-width:95vw; max-height:94vh; border:1px solid var(--gold); }}
</style>
</head>
<body>
<div id="gate">
  <div class="gbox">
    <div class="ey">Anatolia Concept · Bolivia</div>
    <h1>Creative Studio</h1>
    <p>Ingresa la clave de acceso para abrir la biblioteca visual, los 48 Reels mundiales, 138 músicas PRO y el Skill Opus 5.5.</p>
    <input id="pinIn" type="password" inputmode="numeric" maxlength="8" placeholder="••••" autocomplete="off" />
    <button id="pinBtn">Entrar al Studio</button>
    <div class="gerr" id="pinErr"></div>
  </div>
</div>

<div id="lb" onclick="this.style.display='none'"><img id="lbImg" src="" alt="Preview" /></div>

<div id="app">
  <header>
    <div class="brand">
      <h1>Anatolia Creative Studio <span style="font-size:18px;color:#fff;font-family:'SpaceMono-Regular',monospace;">v4.0 · OPUS 5.5</span></h1>
      <div class="sub">Biblioteca 16-fotogramas (4x4) &middot; 48 Reels Mundiales &middot; 138 Músicas PRO &middot; 32 Fuentes &middot; Skill Maestro Anti-Slop</div>
    </div>
    <button class="lockbtn" onclick="lockApp()">🔒 Bloquear</button>
  </header>

  <div class="kpis" id="kpis"></div>

  <div class="tabs">
    <button class="tab active" data-t="pVideos">🎬 Videos Analizados (16f)</button>
    <button class="tab" data-t="pBench">🌍 48 Reels Mundiales (16f)</button>
    <button class="tab" data-t="pMusic">🎵 138 Músicas PRO (12 Playlists)</button>
    <button class="tab" data-t="pDesign">✍️ Ofertas, Fuentes, Color &amp; SFX</button>
    <button class="tab" data-t="pTrans">⚡ Transiciones &amp; Anti-Slop</button>
    <button class="tab" data-t="pVoice">🎙️ Voz en Off &amp; Guiones Bolivia</button>
    <button class="tab" data-t="pSkill">🤖 Opus 5.5 Skill v5.1 · HyperFrames</button>
    <button class="tab" data-t="pDownloads" style="border-color:var(--gold);color:var(--gold);">⬇️ Descargas (Todo el Pack)</button>
  </div>

  <!-- TAB 1: VIDEOS -->
  <section id="pVideos" class="panel active">
    <div class="bar">
      <select id="vAcc"><option value="">Todas las cuentas</option></select>
      <select id="vPol">
        <option value="">Todas las políticas</option>
        <option value="USABLE_FULL">FB/TT Bolivia — Personas SÍ</option>
        <option value="USABLE_CLEAN_NO_PEOPLE">IG/Perú — 100% Sin Personas</option>
        <option value="USABLE_TRIM_ONLY_NO_PEOPLE">IG/Perú — Tramos Limpios</option>
        <option value="BLOCKED_HAS_PEOPLE">Bloqueado (Personas)</option>
      </select>
      <select id="vCat"><option value="">Todas las categorías</option></select>
      <select id="vRole"><option value="">Todos los roles remix</option></select>
      <select id="vTxt">
        <option value="">Texto / VO: Todos</option>
        <option value="osafe">Apto Oferta + Voz en Off</option>
        <option value="no">Sin texto quemado (B-roll puro)</option>
        <option value="yes">Con texto quemado</option>
      </select>
      <select id="vSort">
        <option value="quality">Orden: Calidad &amp; Limpieza</option>
        <option value="viral">Orden: Más Virales (Vistas)</option>
        <option value="hook">Orden: Mayor Hook 0-2s</option>
      </select>
      <select id="vQ">
        <option value="0">Calidad: Todas</option>
        <option value="8">Top Q &ge; 8</option>
        <option value="7">Q &ge; 7</option>
      </select>
      <input class="flt" id="vSearch" placeholder="Buscar descripción, caption original, ciudad, color, rol..." size="30" />
      <span id="vCnt" style="margin-left:auto;color:var(--gold);font-weight:700;"></span>
    </div>
    <div class="grid" id="vGrid"></div>
    <div style="text-align:center;margin-top:18px;">
      <button id="vMore" class="tab" style="display:none;">Cargar más videos...</button>
    </div>
  </section>

  <!-- TAB 2: BENCHMARKS -->
  <section id="pBench" class="panel">
    <div class="bar">
      <select id="bBrand"><option value="">Todas las marcas referentes</option></select>
      <input class="flt" id="bSearch" placeholder="Buscar apertura, transición, oferta, estilo..." size="30" />
      <span id="bCnt" style="margin-left:auto;color:var(--gold);font-weight:700;"></span>
    </div>
    <div class="grid-wide" id="bGrid"></div>
  </section>

  <!-- TAB 3: MUSIC -->
  <section id="pMusic" class="panel">
    <div class="bar">
      <select id="mPl"><option value="">Todas las 12 playlists PRO</option></select>
      <select id="mGroove">
        <option value="0">Groove: Todos</option>
        <option value="7">Groove Top &ge; 7</option>
        <option value="5">Groove &ge; 5</option>
      </select>
      <input class="flt" id="mSearch" placeholder="Buscar título, BPM, estilo..." size="26" />
      <span id="mCnt" style="margin-left:auto;color:var(--gold);font-weight:700;"></span>
    </div>
    <div id="mDesc" style="color:var(--muted);font-size:13px;margin-bottom:14px;"></div>
    <div class="grid" id="mGrid"></div>
  </section>

  <!-- TAB 4: OFFERS, FONTS, COLOR & SFX -->
  <section id="pDesign" class="panel">
    <h2 style="font-family:'Jost-Medium';letter-spacing:.12em;text-transform:uppercase;font-size:16px;color:var(--gold);">Los 5 Sistemas Maestros de Ofertas (Preview Vivo con tus 32 .TTF)</h2>
    <div class="offer-grid">
      <div class="card"><div class="offer-prev" style="background:radial-gradient(circle at 50% 40%,#3a231b,#0e0d0c 85%);">
        <div style="font-family:'Jost-Light';font-size:12px;letter-spacing:.28em;color:#fff;">ANATOLIA CONCEPT</div>
        <div style="font-family:'Jost-Bold';font-size:58px;letter-spacing:.08em;color:#fff;margin:6px 0;">SALE</div>
        <div style="font-family:'Manrope-Bold';font-size:11px;letter-spacing:.16em;color:#f6f4ef;">500+ ALFOMBRAS TURCAS &nbsp;|&nbsp; HASTA 50% OFF</div>
      </div><div class="cbody"><b>1. Jaipur Rugs — Luxury Badge-Free SALE</b><span class="tag">Jost-Bold + Manrope-Bold</span></div></div>
      <div class="card"><div class="offer-prev" style="background:linear-gradient(155deg,#2a241f,#1a1817);">
        <div style="font-family:'PlayfairDisplay-RegularItalic';font-size:22px;color:#f6f4ef;">Presentando</div>
        <div style="font-family:'Manrope-ExtraBold';font-size:10.5px;letter-spacing:.22em;color:#ebe8dd;margin:4px 0;">FÁCIL LIMPIEZA · HIPOALERGÉNICA</div>
        <div style="font-family:'PlayfairDisplay-Bold';font-size:40px;color:#fff;">SEDA TURCA</div>
        <div style="margin-top:12px;background:#934b32;color:#fff;font-family:'Manrope-Bold';font-size:11px;letter-spacing:.12em;padding:6px 14px;">2+ ALFOMBRAS · 20% OFF</div>
      </div><div class="cbody"><b>2. Ruggable — High-CTR Performance Stack</b><span class="tag">PlayfairDisplay + Manrope</span></div></div>
      <div class="card"><div class="offer-prev" style="background:linear-gradient(160deg,#4b3d33,#23221e);">
        <div style="font-family:'SpaceMono-Regular';font-size:12px;letter-spacing:.14em;color:#eceae2;">[ Historia 01 ]</div>
        <div style="font-family:'CormorantGaramond-SemiBold';font-size:40px;color:#fff;margin:8px 0 4px;">Navidad en Casa</div>
        <div style="font-family:'CormorantGaramond-RegularItalic';font-size:18px;color:#eceae2;">( Santa Cruz · Cochabamba · La Paz )</div>
      </div><div class="cbody"><b>3. Zara Home — Editorial Story Lockup</b><span class="tag">SpaceMono + CormorantGaramond</span></div></div>
      <div class="card"><div class="offer-prev" style="background:radial-gradient(circle at 50% 45%,#2b241d,#121110 85%);">
        <div style="font-family:'Jost-Regular';font-size:10px;letter-spacing:.32em;color:#fcfaee;position:absolute;top:16px;">ANATOLIA CONCEPT</div>
        <div style="font-family:'CormorantGaramond-SemiBoldItalic';font-size:56px;color:#d4af68;">ESENCIA</div>
        <div style="font-family:'Jost-Light';font-size:10px;letter-spacing:.24em;color:#aca69f;margin-top:6px;">COLECCIÓN MÁRMOL &amp; ORO</div>
      </div><div class="cbody"><b>4. Nordic Knots + RH — Quiet Luxury Gold</b><span class="tag">CormorantGaramond-SemiBoldItalic</span></div></div>
      <div class="card"><div class="offer-prev" style="background:#8e0000;">
        <div style="font-family:'SpaceMono-Bold';font-size:11px;letter-spacing:.16em;color:#fdeee3;">CAPÍTULO 03 · OFICIO</div>
        <div style="font-family:'Jost-SemiBold';font-size:32px;letter-spacing:.06em;color:#fff;margin:8px 0;">HECHO A MEDIDA</div>
        <div style="font-family:'Inter-SemiBold';font-size:12.5px;color:#f2ca56;margin-top:12px;">“Cada curva se corta y remalla a mano.”</div>
      </div><div class="cbody"><b>5. cc-tapis + Nanimarquina — Arte &amp; Cine</b><span class="tag">SpaceMono + Jost + #F2CA56</span></div></div>
    </div>

    <h2 style="font-family:'Jost-Medium';letter-spacing:.12em;text-transform:uppercase;font-size:16px;color:var(--gold);">8 Combinaciones de Color &amp; 6 Perfiles FFmpeg Color Grading</h2>
    <div class="grid" id="cCombos"></div>
    <div class="grid" id="cGrades" style="margin-top:14px;"></div>

    <h2 style="font-family:'Jost-Medium';letter-spacing:.12em;text-transform:uppercase;font-size:16px;color:var(--gold);margin-top:26px;">8 Sonidos SFX de Estudio (Escuchar en Vivo)</h2>
    <div class="grid" id="cSfx"></div>
  </section>

  <!-- TAB 5: TRANSITIONS & ANTI-SLOP -->
  <section id="pTrans" class="panel">
    <div class="grid" id="tGrid" style="margin-bottom:20px;"></div>
    <pre class="doc" id="docAntiSlop"></pre>
  </section>

  <!-- TAB 6: VOICEOVER & SCRIPTS -->
  <section id="pVoice" class="panel">
    <pre class="doc" id="docVoice"></pre>
  </section>

  <!-- TAB 7: OPUS 5.5 SKILL -->
  <section id="pSkill" class="panel">
    <div class="bar">
      <span style="color:#cbd5e1;font-size:13px;">Skill v5.1 de <b>máxima libertad creativa + motor HyperFrames</b> para <b>Opus 5.5</b> (sincronizado en <code>.agents/skills</code> y <code>.claude/skills</code>).</span>
      <button class="tab active" style="margin-left:auto;" onclick="copySkill()">📋 Copiar SKILL.md</button>
    </div>
    <pre class="doc" id="docSkill"></pre>
  </section>

  <!-- TAB 8: FULL MEDIA DOWNLOADS (GITHUB RELEASES) -->
  <section id="pDownloads" class="panel">
    <div class="card" style="margin-bottom:18px;"><div class="cbody">
      <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px;">
        <div>
          <b style="color:var(--gold);font-size:15px;">Descargar el 100% del Pack en cualquier PC (1 solo comando)</b>
          <div style="color:var(--muted);font-size:12.5px;margin-top:4px;">Todos los 1,088 videos <code>.mp4</code>, 48 Reels mundiales, 179 canciones PRO <code>.mp3</code>, hojas de 16 fotogramas y análisis están alojados en <b>GitHub Releases (<code>v1.0-assets</code>)</b> listos para descargar por paquete o en bloque.</div>
        </div>
        <a id="dlRelUrl" class="tab active" href="https://github.com/KaraAliOsman/anatolia-creative-studio/releases/tag/v1.0-assets" target="_blank" style="text-decoration:none;">Abrir Release en GitHub &rarr;</a>
      </div>
      <pre class="doc" id="dlCmd" style="max-height:none;padding:12px 14px;margin-top:8px;">git clone https://github.com/KaraAliOsman/anatolia-creative-studio.git
cd anatolia-creative-studio
.\\download_all_assets.ps1 -InstallSkill</pre>
      <div style="display:flex;gap:8px;flex-wrap:wrap;">
        <button class="tab" onclick="navigator.clipboard.writeText(document.getElementById('dlCmd').textContent);this.textContent='✅ Comando copiado';setTimeout(()=>this.textContent='📋 Copiar comando Windows',1400)">📋 Copiar comando Windows</button>
        <span style="color:var(--muted);font-size:11.5px;align-self:center;">Opciones rápidas: <code>-OnlyCore</code> (música + 48 Reels + análisis) · <code>-OnlyBolivia</code> (solo cuentas Bolivia) · Mac/Linux: <code>./download_all_assets.sh</code></span>
      </div>
    </div></div>
    <div id="dlSummary" style="color:var(--gold);font-weight:700;margin-bottom:12px;font-size:13px;"></div>
    <div class="grid" id="dlGrid"></div>
  </section>
</div>

<script>
const ACCESS_KEY = "1410";
const gate = document.getElementById('gate');
const app = document.getElementById('app');
const pinIn = document.getElementById('pinIn');
const pinErr = document.getElementById('pinErr');

function unlock() {{
  sessionStorage.setItem('anatolia_pin_ok', '1');
  gate.style.display = 'none';
  app.style.display = 'block';
  bootApp();
}}
function lockApp() {{
  sessionStorage.removeItem('anatolia_pin_ok');
  location.reload();
}}
function tryPin() {{
  if (pinIn.value.trim() === ACCESS_KEY) {{
    pinErr.textContent = '';
    unlock();
  }} else {{
    pinErr.textContent = 'Clave incorrecta. Intenta de nuevo.';
    pinIn.value = '';
    pinIn.focus();
  }}
}}
document.getElementById('pinBtn').onclick = tryPin;
pinIn.onkeydown = e => {{ if (e.key === 'Enter') tryPin(); }};
if (sessionStorage.getItem('anatolia_pin_ok') === '1') unlock(); else pinIn.focus();

// Tabs
document.querySelectorAll('.tab[data-t]').forEach(btn => {{
  btn.onclick = () => {{
    document.querySelectorAll('.tab[data-t]').forEach(b => b.classList.remove('active'));
    document.querySelectorAll('.panel').forEach(p => p.classList.remove('active'));
    btn.classList.add('active');
    document.getElementById(btn.dataset.t).classList.add('active');
  }};
}});

function zoom(src) {{
  document.getElementById('lbImg').src = src;
  document.getElementById('lb').style.display = 'flex';
}}

let booted = false;
let VIDEOS = [], BENCH = [], MUSIC = null, PRESETS = null;
let vFiltered = [], vShown = 60;

async function bootApp() {{
  if (booted) return;
  booted = true;
  const [v, b, m, p] = await Promise.all([
    fetch('data/videos.json').then(r => r.json()),
    fetch('data/benchmarks.json').then(r => r.json()),
    fetch('data/music.json').then(r => r.json()),
    fetch('data/presets.json').then(r => r.json()),
  ]);
  VIDEOS = v; BENCH = b; MUSIC = m; PRESETS = p;

  const s = p.stats;
  document.getElementById('kpis').innerHTML = [
    [s.total_disk_videos, 'Videos Descargados'],
    [s.unique_analyzed, 'Únicos Analizados (16f)'],
    [s.benchmarks, 'Reels Mundiales (16f)'],
    [s.music_tracks, 'Músicas PRO (12 Playlists)'],
    [s.fonts, 'Fuentes .TTF Lujo'],
    [s.sfx, 'SFX de Estudio .WAV'],
  ].map(([n, l]) => `<div class="kpi"><b>${{n}}</b><span>${{l}}</span></div>`).join('');

  // Populate Video filters
  [...new Set(VIDEOS.map(x => x.acc))].sort().forEach(a => vAcc.innerHTML += `<option value="${{a}}">${{a}}</option>`);
  [...new Set(VIDEOS.map(x => x.cat))].sort().forEach(c => vCat.innerHTML += `<option value="${{c}}">${{c}}</option>`);
  [...new Set(VIDEOS.flatMap(x => x.roles || []))].sort().forEach(r => vRole.innerHTML += `<option value="${{r}}">${{r}}</option>`);
  [vAcc, vPol, vCat, vRole, vTxt, vSort, vQ].forEach(el => el.onchange = () => {{ vShown = 60; renderVideos(); }});
  vSearch.oninput = () => {{ vShown = 60; renderVideos(); }};
  vMore.onclick = () => {{ vShown += 60; renderVideos(true); }};
  renderVideos();

  // Populate Benchmarks
  [...new Set(BENCH.map(x => x.brand))].sort().forEach(br => bBrand.innerHTML += `<option value="${{br}}">${{br.toUpperCase()}}</option>`);
  bBrand.onchange = renderBench;
  bSearch.oninput = renderBench;
  renderBench();

  // Populate Music
  MUSIC.playlists.forEach(pl => mPl.innerHTML += `<option value="${{pl.id}}">${{pl.name}} (${{pl.brands_ref}})</option>`);
  mPl.onchange = renderMusic;
  mGroove.onchange = renderMusic;
  mSearch.oninput = renderMusic;
  renderMusic();

  // Design tab
  cCombos.innerHTML = p.combos.map(c => `
    <div class="card">
      <div class="combo-bar">
        <div style="background:${{c.bg}};color:#fff">${{c.bg}}</div>
        <div style="background:${{c.card}};color:#fff">${{c.card}}</div>
        <div style="background:${{c.text}};color:#111">${{c.text}}</div>
        <div style="background:${{c.accent}};color:#fff">${{c.accent}}</div>
      </div>
      <div class="cbody"><b>${{c.name}}</b> <span class="b b-gold">${{c.ref}}</span><span style="color:var(--muted)">${{c.use}}</span></div>
    </div>
  `).join('');

  cGrades.innerHTML = Object.entries(p.grades).map(([k, g]) => `
    <div class="card"><div class="cbody">
      <div><span class="tag">--grade ${{k}}</span> <span class="b b-gold">${{g.brand_ref}}</span></div>
      <div>${{g.mood}}</div>
      <div style="font-family:'SpaceMono-Regular';font-size:10.5px;color:var(--muted);word-break:break-all;">${{g.ffmpeg_vf}}</div>
    </div></div>
  `).join('');

  cSfx.innerHTML = p.sfx.map(f => `
    <div class="card"><div class="cbody">
      <span class="tag">${{f}}</span>
      <audio controls preload="none" src="assets/sfx/${{f}}"></audio>
    </div></div>
  `).join('');

  // Transitions tab
  const trCards = [
    ...Object.values(p.transitions.audio_bridges).map(a => `<div class="card"><div class="cbody"><span class="b b-gold">PUENTE DE AUDIO</span><b>${{a.name}}</b><div>${{a.why}}</div><div style="color:var(--muted)"><b>Cuándo:</b> ${{a.when_to_use}}</div></div></div>`),
    ...p.transitions.visual_transitions.map(t => `<div class="card"><div class="cbody"><span class="tag">${{t.id}} (${{t.duration_sec}}s)</span><b>${{t.name}}</b><div>${{t.rule}}</div><div style="color:var(--muted)"><b>Cuándo:</b> ${{t.when}}</div></div></div>`),
  ];
  tGrid.innerHTML = trCards.join('');
  docAntiSlop.textContent = p.docs.antislop_md;
  docVoice.textContent = p.docs.vo_md;
  docSkill.textContent = p.docs.skill_md;

  // Downloads tab (GitHub Releases v1.0-assets)
  const dls = (p.downloads && p.downloads.bundles) ? p.downloads.bundles : [];
  const totalGb = (dls.reduce((a, b) => a + (b.size_mb || 0), 0) / 1024).toFixed(2);
  dlSummary.textContent = `${{dls.length}} paquetes descargables directos en GitHub Releases · Total: ${{totalGb}} GB`;
  dlGrid.innerHTML = dls.map(b => {{
    const badge = b.policy === 'PEOPLE_OK' ? '<span class="b b-full">Bolivia · Personas SÍ</span>'
      : b.policy === 'NO_PEOPLE' ? '<span class="b b-trim">Solo Producto · Sin Personas</span>'
      : '<span class="b b-gold">' + esc(b.policy) + '</span>';
    return `<div class="card"><div class="cbody">
      <div style="display:flex;justify-content:space-between;gap:6px;align-items:center;">
        <span class="tag">${{esc(b.group)}}</span>
        <span style="color:var(--gold);font-weight:700;font-size:12px;">${{b.size_mb}} MB</span>
      </div>
      <b style="color:#fff;font-size:13.5px;">${{esc(b.title)}}</b>
      <div>${{badge}} <span class="tag">${{esc(b.filename)}}</span></div>
      <div style="color:var(--muted);font-size:11.5px;">${{esc(b.description)}}</div>
      <a class="tab active" href="${{b.url}}" target="_blank" style="text-align:center;text-decoration:none;margin-top:6px;">⬇️ Descargar ZIP (${{b.size_mb}} MB)</a>
    </div></div>`;
  }}).join('');
}}

function polTag(p) {{
  if (p==='USABLE_FULL') return '<span class="b b-full">Bolivia · Personas SÍ</span>';
  if (p==='USABLE_CLEAN_NO_PEOPLE') return '<span class="b b-clean">IG/Perú · 100% Limpio</span>';
  if (p==='USABLE_TRIM_ONLY_NO_PEOPLE') return '<span class="b b-trim">IG/Perú · Solo Tramos</span>';
  return '<span class="b b-block">Bloqueado</span>';
}}

function esc(s) {{ return String(s||'').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;'); }}
function copyVideoContext(key) {{
  const item = VIDEOS.find(v => v.key === key);
  if (!item) return;
  const txt = `VIDEO: ${{item.key}} (${{item.pol}})\\n` + (item.desc || item.sum);
  navigator.clipboard.writeText(txt);
}}

function renderVideos() {{
  const acc = vAcc.value, pol = vPol.value, cat = vCat.value, role = vRole.value, txt = vTxt.value, srt = vSort.value, mq = +vQ.value, q = vSearch.value.toLowerCase();
  vFiltered = VIDEOS.filter(x =>
    (!acc || x.acc===acc) && (!pol || x.pol===pol) && (!cat || x.cat===cat) &&
    (!role || (x.roles||[]).includes(role)) &&
    (!txt || (txt==='osafe' ? x.osafe : txt==='no' ? !x.txt : x.txt)) && (x.q >= mq) &&
    (!q || (x.sum+' '+(x.cap||'')+' '+(x.city||'')+' '+(x.roles||[]).join(' ')+' '+(x.topics||[]).join(' ')+' '+x.styles.join(' ')+' '+x.colors.join(' ')+' '+x.key).toLowerCase().includes(q))
  );
  if (srt === 'viral') vFiltered.sort((a,b) => (b.views||0)-(a.views||0) || (b.likes||0)-(a.likes||0));
  else if (srt === 'hook') vFiltered.sort((a,b) => (b.h||0)-(a.h||0) || (b.q||0)-(a.q||0));
  else vFiltered.sort((a,b) => (b.osafe?1:0)-(a.osafe?1:0) || (b.q||0)-(a.q||0) || (b.h||0)-(a.h||0));

  vCnt.textContent = `${{vFiltered.length}} videos`;
  const slice = vFiltered.slice(0, vShown);
  vGrid.innerHTML = slice.map(x => `
    <div class="card">
      <img loading="lazy" src="${{x.sheet}}" alt="${{x.key}}" onclick="zoom('${{x.sheet}}')" />
      <div class="cbody">
        <div style="display:flex;justify-content:space-between;gap:6px;flex-wrap:wrap;">
          <b style="font-family:'SpaceMono-Regular';font-size:11.5px;color:#fff;">${{x.key}}</b>
          <span style="color:var(--muted);font-size:11px;">Q:${{x.q}} · H:${{x.h}} · ${{x.dur}}s · ${{x.fps}}fps ${{x.views?'· '+x.views.toLocaleString()+'v':''}}</span>
        </div>
        <div>
          ${{polTag(x.pol)}} <span class="tag">${{x.cat}}</span>
          ${{x.osafe?'<span class="b b-clean">VO &amp; OFERTA OK</span>':(x.txt?'<span class="tag">TXT</span>':'<span class="tag">B-ROLL</span>')}}
          ${{x.slowmo?'<span class="b b-gold">60FPS</span>':''}}
        </div>
        <div style="display:flex;flex-wrap:wrap;gap:4px;">${{(x.roles||[]).slice(0,4).map(r => `<span class="tag" style="color:var(--gold);">${{r}}</span>`).join('')}}</div>
        <div><b>Descripción visual:</b> ${{esc(x.sum)}}</div>
        ${{x.cap ? `<div style="font-size:11.5px;color:#d6d1c7;background:rgba(255,255,255,.03);border-left:2px solid var(--gold);padding:6px 8px;"><b>Contexto original (${{esc(x.city)}}${{x.date?' · '+x.date:''}}):</b> ${{esc(x.cap.slice(0,220))}}${{x.cap.length>220?'…':''}}</div>` : ''}}
        <div style="color:var(--muted);font-size:11.5px;"><b>Estilos:</b> ${{x.styles.join(', ')}} · <b>Colores:</b> ${{x.colors.join(', ')}} · <b>Cámara:</b> ${{esc(x.motion)}}</div>
        <div class="segs">${{x.segs.length ? x.segs.map(s => `${{s.start}}s–${{s.end}}s (${{s.has_people?'Personas OK':'Limpio'}}): ${{s.desc}}`).join('<br/>') : 'Sin tramos limpios'}}</div>
        <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;margin-top:4px;">
          <button class="tab" style="padding:4px 10px;font-size:11px;" onclick="copyVideoContext('${{x.key}}');this.textContent='✅ Dossier copiado';setTimeout(()=>this.textContent='📋 Copiar Dossier Agente',1400)">📋 Copiar Dossier Agente</button>
          ${{x.url ? `<a class="lnk" href="${{x.url}}" target="_blank">Post original &rarr;</a>` : ''}}
        </div>
      </div>
    </div>
  `).join('');
  vMore.style.display = vFiltered.length > vShown ? 'inline-block' : 'none';
}}

function renderBench() {{
  const br = bBrand.value, q = bSearch.value.toLowerCase();
  const list = BENCH.filter(x => (!br || x.brand===br) && (!q || JSON.stringify(x).toLowerCase().includes(q)));
  bCnt.textContent = `${{list.length}} Reels mundiales`;
  bGrid.innerHTML = list.map(t => `
    <div class="card">
      <img loading="lazy" src="${{t.sheet}}" alt="${{t.key}}" onclick="zoom('${{t.sheet}}')" />
      <div class="cbody">
        <div style="display:flex;justify-content:space-between;gap:6px;flex-wrap:wrap;">
          <b style="color:#fff;">${{t.brand.toUpperCase()}} · ${{t.archetype}}</b>
          <span class="b b-gold">${{t.dur}}s · ${{t.shots}} planos (${{t.avg}}s/corte)</span>
        </div>
        <div><b>Apertura 0–2s:</b> ${{t.opening}}</div>
        <div><b>Transiciones:</b> ${{t.trans.join(' · ')}}</div>
        <div><b>Luz &amp; Color:</b> ${{t.grade}}</div>
        <div><b>Texto / Oferta:</b> ${{t.text}}</div>
        <div class="segs"><b>Adaptación Anatolia:</b> ${{t.adapt}}</div>
        <a class="lnk" href="${{t.url}}" target="_blank">Abrir Reel original en Instagram &rarr;</a>
      </div>
    </div>
  `).join('');
}}

function renderMusic() {{
  const pl = mPl.value, mg = +mGroove.value, q = mSearch.value.toLowerCase();
  const pObj = MUSIC.playlists.find(x => x.id === pl);
  mDesc.textContent = pObj ? `${{pObj.use_for}} · Voz en off: ${{pObj.voiceover_fit || 'Apta con ducking'}}` : `Catálogo completo de ${{MUSIC.tracks.length}} pistas PRO instaladas localmente en music_library_pro/.`;
  const list = MUSIC.tracks.filter(t => (!pl || t.pl===pl) && (t.groove >= mg) && (!q || (t.title+' '+t.pln+' '+t.file).toLowerCase().includes(q)));
  mCnt.textContent = `${{list.length}} canciones`;
  mGrid.innerHTML = list.map(t => `
    <div class="card"><div class="cbody">
      <div style="display:flex;justify-content:space-between;gap:6px;align-items:center;">
        <b style="color:#fff;">${{t.title.slice(0,58)}}</b>
        <span class="b b-gold">BPM~${{t.bpm}} · G:${{t.groove}}</span>
      </div>
      <div style="color:var(--muted);font-size:11.5px;">${{t.pln}} · ${{t.dur}}s · mejor inicio: <b style="color:var(--gold);">${{t.start}}s</b> · ${{t.energy}}</div>
      <div class="tag">${{t.file}}</div>
      <a class="lnk" href="${{t.url}}" target="_blank">Escuchar referencia en YouTube &rarr;</a>
    </div></div>
  `).join('');
}}

function copySkill() {{
  navigator.clipboard.writeText(docSkill.textContent);
  alert('SKILL.md v5.0 copiado al portapapeles.');
}}
</script>
</body>
</html>"""
    (DOCS / "index.html").write_text(index_html, encoding="utf-8")

    # 6) README.md + .gitignore
    readme = f"""# Anatolia Creative Studio v4.0 — Opus 5.5 Production Hub

Sistema profesional de dirección creativa, referencias mundiales, activos tipográficos/sonoros y automatización de video para **Anatolia Concept (Bolivia)**.

- **Portal Live (GitHub Pages):** protegido con clave simple `1410` (`docs/index.html`).
- **Skill Maestro para Agentes (Opus 5.5 / Antigravity):** [`skill/anatolia-creative-director/SKILL.md`](skill/anatolia-creative-director/SKILL.md)
- **Activos incluidos en este repositorio:**
  - **{len(bm_web)} Reels Mundiales** deconstruidos plano a plano con vistas previas de **16 fotogramas (4x4)**.
  - **{len(vid_web)} videos únicos analizados** con sus vistas previas 4x4, políticas de personas y segmentos limpios.
  - **Catálogo completo de {len(mus_web['tracks'])} canciones PRO** en **{len(mus_web['playlists'])} playlists** (archivos `.mp3` locales instalados con `scripts/taste_music_installer.py` + `scripts/music_library_v2_expand.py`).
  - **32 fuentes `.ttf` comerciales libres** + **8 SFX `.wav` de estudio** + **6 Color Grades FFmpeg** + **7 Transiciones y Puentes J-Cut/L-Cut**.
  - **Suite completa de automatización (`scripts/`)**: `query_assets.py`, `master_ad_engine.py`, `bulk_downloader.py`, `extract_frames_16.py`, `taste_music_installer.py`, `analyze_workflow.py`.

## Descargar el 100% de los Videos (.mp4) y Música (.mp3) desde GitHub

Todos los archivos pesados (**1,088 videos `.mp4` propios**, **48 Reels mundiales `.mp4`**, **179 pistas `.mp3` PRO**, y **1,088 hojas de 16 fotogramas**) están empaquetados y listos en [**GitHub Releases (`v1.0-assets`)**](https://github.com/KaraAliOsman/anatolia-creative-studio/releases/tag/v1.0-assets).

### Instalación completa en 1 comando (Windows PowerShell)
```powershell
git clone https://github.com/KaraAliOsman/anatolia-creative-studio.git
cd anatolia-creative-studio
.\\download_all_assets.ps1 -InstallSkill
```
- Solo música + 48 Reels + análisis: `.\\download_all_assets.ps1 -OnlyCore`
- Solo cuentas oficiales Bolivia + música + análisis: `.\\download_all_assets.ps1 -OnlyBolivia`
- Mac / Linux: `./download_all_assets.sh`
"""
    (REPO / "README.md").write_text(readme, encoding="utf-8")
    (REPO / ".gitignore").write_text("*.mp4\n*.mp3\n*.mkv\n__pycache__/\n.tmp_*\n", encoding="utf-8")

    # Check total repo size in MB
    total_bytes = sum(p.stat().st_size for p in REPO.rglob("*") if p.is_file() and ".git" not in p.parts)
    print(f"=== PORTAL REPO BUILT: {REPO} ({total_bytes / 1e6:.1f} MB total) ===")
    print(f"  Videos indexed in portal:     {len(vid_web)}")
    print(f"  Global benchmarks in portal:  {len(bm_web)}")
    print(f"  High-taste music tracks:      {len(mus_web['tracks'])}")


if __name__ == "__main__":
    update_skill_v4()
    build_repo()
