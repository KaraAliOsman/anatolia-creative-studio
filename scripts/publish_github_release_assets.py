#!/usr/bin/env python3
r"""
Packages ALL local Anatolia Concept media assets (1,088 raw videos, 48 global benchmark Reels,
179 PRO music MP3s, 1,088 16-frame sheets, analysis JSONs, fonts & SFX) into clean,
<1.2GB ZIP bundles (ZIP_STORED for fast zero-loss packaging) and uploads them to
GitHub Release `v1.0-assets` on `KaraAliOsman/anatolia-creative-studio`.

Also writes `c:\Users\alios\Downloads\anatolia_video_factory\analysis\release_manifest.json`
so the live portal (`docs/index.html`) and `download_all_assets.ps1` have exact URLs & sizes.
"""

import json
import subprocess
import sys
import time
import zipfile
from pathlib import Path

SRC = Path(r"c:\Users\alios\Downloads\anatolia_video_factory")
TMP_DIR = SRC / ".tmp_release_zips"
MANIFEST_OUT = SRC / "analysis" / "release_manifest.json"
REPO = "KaraAliOsman/anatolia-creative-studio"
TAG = "v1.0-assets"

BUNDLES = [
    {
        "filename": "01_music_library_pro.zip",
        "title": "Biblioteca Musical PRO (179 pistas MP3 · 12 playlists)",
        "group": "Música & Referencias",
        "policy": "LIBRE",
        "description": "Todas las canciones instrumentales curadas en music_library_pro/ + music_catalog.json.",
        "paths": [("music_library_pro", None)],
    },
    {
        "filename": "02_global_benchmark_reels.zip",
        "title": "48 Reels Mundiales de Lujo (.mp4 + deconstrucciones)",
        "group": "Música & Referencias",
        "policy": "REFERENCIA",
        "description": "48 Reels .mp4 de Nordic Knots, Ruggable, cc-tapis, Jaipur, Zara Home, Jacquemus, Loewe, Cold Picnic, Studio McGee, B&O, AD y Aesop + hojas 16f + JSON.",
        "paths": [
            ("brand_references/benchmark_reels", None),
            ("brand_references/benchmark_sheets_16", None),
            ("brand_references/benchmark_teardowns.json", None),
            ("brand_references/benchmark_audio_forensics.json", None),
            ("brand_references/brand_dna_master.json", None),
            ("brand_references/fonts", None),
            ("brand_references/sfx", None),
            ("brand_references/presets", None),
        ],
    },
    {
        "filename": "03_analysis_and_16f_sheets.zip",
        "title": "Análisis Completo, Descripciones (621) y 1,088 Hojas 16 Fotogramas",
        "group": "Análisis & Skill",
        "policy": "SISTEMA",
        "description": "catalog.json, video_descriptions_master.json, 12 catálogos MD por cuenta, 201 tomas continuas scdet, inventory.json, 1,088 hojas 4x4 (16f), scripts y Skill v5.0.",
        "paths": [
            ("analysis", None),
            ("contact_sheets_16", None),
            ("inventory.json", None),
            ("scripts", None),
            ("agent_skill", None),
            ("recipes", None),
        ],
    },
    # Bolivia (People Allowed)
    {"filename": "04_raw_fb_anatoliabolivia.zip", "title": "Videos Facebook — Anatolia Bolivia (116 .mp4)", "group": "Videos Propios Bolivia (Personas SÍ)", "policy": "PEOPLE_OK", "description": "Cuenta oficial Facebook Cochabamba/Bolivia (videos .mp4 + metadata .info.json).", "paths": [("raw/fb_anatoliabolivia", None)]},
    {"filename": "05_raw_fb_AnatoliaconceptSC.zip", "title": "Videos Facebook — Anatolia Santa Cruz (32 .mp4)", "group": "Videos Propios Bolivia (Personas SÍ)", "policy": "PEOPLE_OK", "description": "Cuenta oficial Facebook Santa Cruz (videos .mp4 + metadata .info.json).", "paths": [("raw/fb_AnatoliaconceptSC", None)]},
    {"filename": "06_raw_fb_anatoliaconcept_lp.zip", "title": "Videos Facebook — Anatolia La Paz (145 .mp4)", "group": "Videos Propios Bolivia (Personas SÍ)", "policy": "PEOPLE_OK", "description": "Cuenta oficial Facebook La Paz (videos .mp4 + metadata .info.json).", "paths": [("raw/fb_anatoliaconcept_lp", None)]},
    {"filename": "07_raw_tt_anatolia_concept_cbba.zip", "title": "Videos TikTok — Anatolia Cochabamba (181 .mp4)", "group": "Videos Propios Bolivia (Personas SÍ)", "policy": "PEOPLE_OK", "description": "Cuenta oficial TikTok Cochabamba (videos .mp4 + metadata .info.json).", "paths": [("raw/tt_anatolia_concept_cbba", None)]},
    {"filename": "08_raw_tt_anatoliaconcept_s.zip", "title": "Videos TikTok — Anatolia Santa Cruz (96 .mp4)", "group": "Videos Propios Bolivia (Personas SÍ)", "policy": "PEOPLE_OK", "description": "Cuenta oficial TikTok Santa Cruz (videos .mp4 + metadata .info.json).", "paths": [("raw/tt_anatoliaconcept_s", None)]},
    {"filename": "09_raw_ig_anatoliaconcept_cbba.zip", "title": "Videos Instagram — Anatolia Cochabamba (62 .mp4)", "group": "Videos Propios Bolivia (Personas SÍ)", "policy": "PEOPLE_OK", "description": "Cuenta oficial Instagram Cochabamba (videos .mp4 + metadata .info.json).", "paths": [("raw/ig_anatoliaconcept_cbba", None)]},
    {"filename": "10_raw_ig_anatoliaconcept_lapaz.zip", "title": "Videos Instagram — Anatolia La Paz (30 .mp4)", "group": "Videos Propios Bolivia (Personas SÍ)", "policy": "PEOPLE_OK", "description": "Cuenta oficial Instagram La Paz (videos .mp4 + metadata .info.json).", "paths": [("raw/ig_anatoliaconcept_lapaz", None)]},
    {"filename": "11_raw_ig_anatolia_santacruz.zip", "title": "Videos Instagram — Anatolia Santa Cruz (23 .mp4)", "group": "Videos Propios Bolivia (Personas SÍ)", "policy": "PEOPLE_OK", "description": "Cuenta oficial Instagram Santa Cruz (videos .mp4 + metadata .info.json).", "paths": [("raw/ig_anatolia_santacruz", None)]},
    # External / Peru (NO PEOPLE)
    {"filename": "12_raw_ig_casalfombras_NO_PEOPLE.zip", "title": "Videos Instagram — @casalfombras (91 .mp4 · SIN PERSONAS)", "group": "Videos Externos / Perú (Solo Producto)", "policy": "NO_PEOPLE", "description": "Solo usar tramos limpios sin personas (videos .mp4 + .info.json).", "paths": [("raw/ig_casalfombras", None)]},
    {"filename": "13_raw_ig_alfombras_turcas_NO_PEOPLE.zip", "title": "Videos Instagram — @alfombras.turcas (44 .mp4 · SIN PERSONAS)", "group": "Videos Externos / Perú (Solo Producto)", "policy": "NO_PEOPLE", "description": "Solo usar tramos limpios sin personas (videos .mp4 + .info.json).", "paths": [("raw/ig_alfombras_turcas", None)]},
    {"filename": "14_raw_ig_mundo_de_alfombras_NO_PEOPLE.zip", "title": "Videos Instagram — @mundo_de_alfombras (134 .mp4 · SIN PERSONAS)", "group": "Videos Externos / Perú (Solo Producto)", "policy": "NO_PEOPLE", "description": "Solo usar tramos limpios sin personas (videos .mp4 + .info.json).", "paths": [("raw/ig_mundo_de_alfombras", None)]},
    {"filename": "15_raw_tt_anatoliaconcept_peru_NO_PEOPLE.zip", "title": "Videos TikTok — @anatoliaconcept Lima (134 .mp4 · SIN PERSONAS)", "group": "Videos Externos / Perú (Solo Producto)", "policy": "NO_PEOPLE", "description": "Cuenta hermana Lima, Perú — solo usar tramos limpios sin personas ni direcciones de Perú.", "paths": [("raw/tt_anatoliaconcept", None)]},
]


def run(cmd: list[str], check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True, check=check)


def ensure_release():
    res = run(["gh", "release", "view", TAG, "-R", REPO, "--json", "assets"], check=False)
    if res.returncode == 0:
        data = json.loads(res.stdout)
        existing = {a["name"]: a for a in data.get("assets", [])}
        print(f"[RELEASE EXISTS] {TAG} with {len(existing)} existing assets.", flush=True)
        return existing
    notes = (
        "Backup completo y descargable de TODOS los archivos multimedia de **Anatolia Creative Studio** "
        "(1,088 videos `.mp4` de las 12 cuentas, 48 Reels mundiales `.mp4`, 179 canciones `.mp3` PRO, "
        "1,088 hojas de 16 fotogramas, análisis y descripciones).\n\n"
        "### Descarga automática en 1 comando (Windows PowerShell)\n"
        "```powershell\n"
        "git clone https://github.com/KaraAliOsman/anatolia-creative-studio.git\n"
        "cd anatolia-creative-studio\n"
        ".\\download_all_assets.ps1\n"
        "```"
    )
    run(["gh", "release", "create", TAG, "-R", REPO, "--title", "Anatolia Creative Studio — Full Media & Assets Pack (v1.0)", "--notes", notes], check=True)
    print(f"[RELEASE CREATED] {TAG}", flush=True)
    return {}


def build_zip(bundle: dict, dst_zip: Path) -> tuple[int, float]:
    count = 0
    with zipfile.ZipFile(dst_zip, "w", compression=zipfile.ZIP_STORED, allowZip64=True) as zf:
        for rel_str, _ in bundle["paths"]:
            p = SRC / rel_str
            if not p.exists():
                continue
            if p.is_file():
                zf.write(p, arcname=rel_str.replace("\\", "/"))
                count += 1
            else:
                for f in sorted(p.rglob("*")):
                    if f.is_file() and f.name != "release_manifest.json" and "__pycache__" not in f.parts:
                        arc = f.relative_to(SRC).as_posix()
                        zf.write(f, arcname=arc)
                        count += 1
    size_mb = round(dst_zip.stat().st_size / (1024 * 1024), 1)
    return count, size_mb


def main():
    TMP_DIR.mkdir(parents=True, exist_ok=True)
    existing = ensure_release()
    manifest = []

    for i, b in enumerate(BUNDLES, 1):
        fname = b["filename"]
        dl_url = f"https://github.com/{REPO}/releases/download/{TAG}/{fname}"
        if fname in existing and existing[fname].get("size", 0) > 10000:
            sz_mb = round(existing[fname]["size"] / (1024 * 1024), 1)
            print(f"[{i}/{len(BUNDLES)}] SKIP (already uploaded): {fname} ({sz_mb} MB)", flush=True)
            manifest.append({
                "filename": fname, "title": b["title"], "group": b["group"],
                "policy": b["policy"], "description": b["description"],
                "size_mb": sz_mb, "url": dl_url,
            })
            continue

        zpath = TMP_DIR / fname
        t0 = time.time()
        print(f"[{i}/{len(BUNDLES)}] Zipping {fname}...", flush=True)
        fcnt, sz_mb = build_zip(b, zpath)
        t_zip = round(time.time() - t0, 1)
        print(f"    Zipped {fcnt} files ({sz_mb} MB) in {t_zip}s -> Uploading to GitHub Release...", flush=True)

        t1 = time.time()
        uploaded = False
        for attempt in range(1, 4):
            res = run(["gh", "release", "upload", TAG, str(zpath), "-R", REPO, "--clobber"], check=False)
            if res.returncode == 0:
                uploaded = True
                break
            print(f"    Retry {attempt}/3 failed: {res.stderr.strip()[:200]}", flush=True)
            time.sleep(5 * attempt)

        if not uploaded:
            print(f"    ERROR uploading {fname}!", flush=True)
            sys.exit(1)

        t_up = round(time.time() - t1, 1)
        print(f"    UPLOADED {fname} ({sz_mb} MB) in {t_up}s!", flush=True)
        try:
            zpath.unlink()
        except Exception:
            pass

        manifest.append({
            "filename": fname, "title": b["title"], "group": b["group"],
            "policy": b["policy"], "description": b["description"],
            "files": fcnt, "size_mb": sz_mb, "url": dl_url,
        })
        # Save manifest incrementally so progress is never lost
        MANIFEST_OUT.write_text(json.dumps({"repo": REPO, "tag": TAG, "release_url": f"https://github.com/{REPO}/releases/tag/{TAG}", "bundles": manifest}, ensure_ascii=False, indent=2), encoding="utf-8")

    try:
        TMP_DIR.rmdir()
    except Exception:
        pass

    total_mb = round(sum(x["size_mb"] for x in manifest), 1)
    print(f"\n=== ALL {len(manifest)} BUNDLES LIVE ON GITHUB RELEASES ({total_mb} MB / {total_mb/1024:.2f} GB) ===", flush=True)


if __name__ == "__main__":
    main()
