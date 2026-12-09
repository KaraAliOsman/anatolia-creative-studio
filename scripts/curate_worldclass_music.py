#!/usr/bin/env python3
r"""
Ruthlessly PURGES generic YouTube stock/vlog/Infraction/phonk/gaming/lofi slop from
`music_library_pro/` and rebuilds a world-class, museum-curated music library inspired by
top international Turkish rug houses (Stepevi, Dhoku, Haremlique Istanbul, Vakko Home)
and global luxury design houses (Nordic Knots, Zara Home, Jacquemus, Loewe, Beni Rugs, AD).

10 Curated Playlists (~95–105 tracks):
  TIER A — EDITORIAL & REELS CINEMA (Real Iconic Artists for Organic Reels/TikTok & High-Taste Direction):
    01_istanbul_anatolian_modern      — Islandman, Oceanvs Orientalis, Bedouin, Altin Gun, Satori
    02_turkish_atelier_oud_kanun      — Authentic Turkish oud, kanun, ney & Anatolian chamber cinema
    03_khruangbin_analog_groove       — Khruangbin, Hermanos Gutierrez, Parcels, Men I Trust, L'Imperatrice
    04_european_felt_piano_strings    — Nils Frahm, Olafur Arnalds, Hania Rani, Max Richter, Joep Beving, Satie
    05_real_vinyl_jazz_trio           — Bill Evans, Chet Baker, Ahmad Jamal, Stan Getz, Alfa Mist, BBNG
    06_french_chic_mediterranean      — Air, Polo & Pan, Bonobo, Nicola Cruz, Parra for Cuva, Francoise Hardy inst.
    07_minimal_analog_architecture    — Kiasmos, Rival Consoles, Floating Points, Four Tet, Christian Loffler
  TIER B — COMMERCIAL / PAID-ADS-FRIENDLY INSTRUMENTALS (Curated Non-Slop Acoustic, Oud, Jazz & Cinema):
    08_ads_safe_anatolian_organic     — Clean instrumental Anatolian oud/baglama organic grooves (zero EDM/vlog)
    09_ads_safe_felt_piano_chamber    — Intimate solo piano, cello & warm acoustic strings (zero epic trailer)
    10_ads_safe_boutique_jazz_lounge  — Authentic upright-bass & brushed-drum jazz trio (zero lofi hiphop)
"""

import concurrent.futures
import json
import re
import shutil
import subprocess
import time
from pathlib import Path
import numpy as np

BASE = Path(r"c:\Users\alios\Downloads\anatolia_video_factory")
MUSIC_DIR = BASE / "music_library_pro"
CATALOG_OUT = MUSIC_DIR / "music_catalog.json"

BANNED_WORDS = [
    "infraction", "cyberpunk", "phonk", "gaming", "workout", "sport", "vlog",
    "lukrembo", "massobeats", "ncs", "trap", "dubstep", "hardstyle", "techno acid",
    "8d audio", "slowed", "reverb", "sped up", "nightcore", "karaoke", "tutorial",
    "live concert", "full album", "1 hour", "2 hours", "3 hours", "mix 202", "playlist",
    "podcast", "interview", "reaction", "review", "making of", "how to",
]

PLAYLISTS = [
    {
        "id": "01_istanbul_anatolian_modern",
        "name": "Istanbul & Anatolia Modern — Organic Electronic & Bağlama",
        "tier": "EDITORIAL_REELS",
        "brands_ref": "Stepevi · Dhoku · Haremlique Istanbul · Anatolia Concept",
        "voiceover_fit": "Excelente en tramos instrumentales con ducking -12dB",
        "use_for": "ADN turco contemporáneo de lujo: desenrollados, arquitectura moderna, identidad Anatolia internacional.",
        "queries": [
            "Islandman Agit official audio",
            "Islandman Rest in Space official audio",
            "Islandman Kaybola official audio",
            "Oceanvs Orientalis Tarlabasi official audio",
            "Oceanvs Orientalis The Cube official audio",
            "Bedouin Whistleman original mix",
            "Satori Umama official audio",
            "Altin Gun Goca Dunya official audio",
            "Altin Gun Supurgesi Yoncadan official audio",
            "Armen Miran Precious Story original mix",
            "Be Svendsen Twilight in Tankwa",
            "Derya Yildirim Grup Simsek Darildim",
        ],
    },
    {
        "id": "02_turkish_atelier_oud_kanun",
        "name": "Anatolian Atelier — Master Oud, Kanun & Ney Cinema",
        "tier": "EDITORIAL_REELS",
        "brands_ref": "Haremlique Istanbul · Vakko Home · Jaipur Rugs · Artesanía Persa",
        "voiceover_fit": "Ideal para storytelling pausado y detalle macro de alfombras persas",
        "use_for": "Planos macro de medallones persas, telares, herencia, coleccionistas y piezas de museo.",
        "queries": [
            "Goksel Baktagir Garip kanun",
            "Yurdal Tokcan Hicaz Saz Semaisi oud",
            "Ara Dinkjian Picture instrumental",
            "Mercan Dede Ab-i Hayat",
            "Omar Faruk Tekbilek I Love You instrumental",
            "Anouar Brahem Le pas du chat noir",
            "Anouar Brahem Conte de l'incroyable amour",
            "Le Trio Joubran Masar oud",
            "Farid Farjad Golha violin",
            "Kayhan Kalhor kamancheh solo",
        ],
    },
    {
        "id": "03_khruangbin_analog_groove",
        "name": "Warm Analog Groove — Desert Guitar & Design-World Chic",
        "tier": "EDITORIAL_REELS",
        "brands_ref": "Beni Rugs · Architectural Digest · Jacquemus · Studio McGee",
        "voiceover_fit": "Muy buena cama cálida sin fatiga",
        "use_for": "Salas luminosas, recorridos de casa, comparativas de modelos, vibra cosmopolita sin cliché.",
        "queries": [
            "Khruangbin White Gloves official audio",
            "Khruangbin August 10 official audio",
            "Khruangbin Friday Morning official audio",
            "Khruangbin Maria Tambien official audio",
            "Hermanos Gutierrez El Bueno y el Malo",
            "Hermanos Gutierrez Tres Hermanos",
            "Hermanos Gutierrez Cerca de Ti",
            "Parcels Overnight instrumental",
            "L Imperatrice Vanille Fraise",
            "Men I Trust Lauren instrumental",
            "Tommy Guerrero Road to Knowhere",
        ],
    },
    {
        "id": "04_european_felt_piano_strings",
        "name": "European Gallery — Intimate Felt Piano & Chamber Strings",
        "tier": "EDITORIAL_REELS",
        "brands_ref": "Nordic Knots · Zara Home · Loewe · Aesop · Nanimarquina",
        "voiceover_fit": "Perfecta para voz en off íntima o cine editorial silencioso",
        "use_for": "Puertas que se abren, comedores en 60fps, cierre de año sobrio, calma arquitectónica.",
        "queries": [
            "Nils Frahm Says official audio",
            "Nils Frahm Ambre official audio",
            "Olafur Arnalds Near Light",
            "Olafur Arnalds Saman",
            "Hania Rani Esja official audio",
            "Hania Rani Glass official audio",
            "Max Richter On The Nature of Daylight",
            "Joep Beving Sleeping Lotus",
            "Chilly Gonzales Overnight piano",
            "Yann Tiersen Comptine d un autre ete",
            "Erik Satie Gymnopedie No 1 piano",
        ],
    },
    {
        "id": "05_real_vinyl_jazz_trio",
        "name": "5-Star Hotel Lobby — Authentic Vinyl Jazz Trio & December Warmth",
        "tier": "EDITORIAL_REELS",
        "brands_ref": "Zara Home Holiday · Vakko Home · Ralph Lauren Home · RH",
        "voiceover_fit": "Cálida y sofisticada para Navidad/diciembre sin villancicos cursis",
        "use_for": "Diciembre, cenas en casa, salas iluminadas, elegancia nocturna atemporal.",
        "queries": [
            "Bill Evans Trio Autumn Leaves",
            "Bill Evans Peace Piece",
            "Chet Baker Almost Blue instrumental",
            "Ahmad Jamal Poinciana",
            "Stan Getz Joao Gilberto Corcovado instrumental",
            "Miles Davis Blue in Green",
            "Alfa Mist Antiphon",
            "BADBADNOTGOOD Time Moves Slow instrumental",
            "Yussef Dayes Black Classical Music",
            "Ryo Fukui Scenery",
        ],
    },
    {
        "id": "06_french_chic_mediterranean",
        "name": "Mediterranean & French Touch — Sunlit Editorial & Organic Rhythm",
        "tier": "EDITORIAL_REELS",
        "brands_ref": "Jacquemus · cc-tapis · Mudo Concept · Zara Home Summer",
        "voiceover_fit": "Ligera, aireada y moderna",
        "use_for": "Interiores luminosos, colores frescos, transiciones creativas de showroom a hogar.",
        "queries": [
            "Air La Femme d Argent",
            "Polo and Pan Canopee",
            "Polo and Pan Dorothy",
            "Bonobo Kerala",
            "Bonobo Cirrus",
            "Nicola Cruz Cumbia del Olvido",
            "Parra for Cuva Paspatou",
            "Nuages Dreams official audio",
            "Bicep Glue official audio",
            "French 79 Hometown",
        ],
    },
    {
        "id": "07_minimal_analog_architecture",
        "name": "Minimal Analog Pulse — Runway & Dark Architecture",
        "tier": "EDITORIAL_REELS",
        "brands_ref": "Bang & Olufsen · Loewe · Beymen Home · Stepevi Dark Collection",
        "voiceover_fit": "Precisa y contenida para cortes arquitectónicos",
        "use_for": "Alfombras negras y mármol, contraste moderno, montaje geométrico limpio.",
        "queries": [
            "Kiasmos Blurred official audio",
            "Kiasmos Looped official audio",
            "Rival Consoles Articulation",
            "Christian Loffler Haul",
            "Floating Points Silhouettes",
            "Four Tet Lush",
            "Moderat A New Error",
            "Apparat Goodbye instrumental",
            "Max Cooper Repetition",
            "Ben Bohmer Breathing instrumental",
        ],
    },
    {
        "id": "08_ads_safe_anatolian_organic",
        "name": "Ads-Safe · Anatolian & Mediterranean Acoustic Organic",
        "tier": "ADS_SAFE_INSTRUMENTAL",
        "brands_ref": "Anatolia Concept Meta Ads · Stepevi · Jaipur Rugs",
        "voiceover_fit": "100% instrumental limpia, ideal para pauta pagada en Meta/TikTok",
        "use_for": "Anuncios pagados con identidad turca/mediterránea elegante sin riesgo editorial ni música stock barata.",
        "queries": [
            "turkish oud instrumental ambient cinema acoustic",
            "anatolian baglama modern downtempo instrumental",
            "middle eastern acoustic nylon guitar minimal instrumental",
            "istanbul sunset organic house instrumental oud",
            "persian tar setar modern ambient instrumental",
            "mediterranean acoustic guitar warm minimal cinematic",
            "kanun solo turkish classical peaceful instrumental",
            "desert organic downtempo percussion oud instrumental",
        ],
    },
    {
        "id": "09_ads_safe_felt_piano_chamber",
        "name": "Ads-Safe · Intimate Felt Piano & Solo Cello",
        "tier": "ADS_SAFE_INSTRUMENTAL",
        "brands_ref": "Nordic Knots · Zara Home · Aesop (Pauta Pagada)",
        "voiceover_fit": "Máxima claridad para voz en off comercial a -14 LUFS",
        "use_for": "Anuncios de pauta sobrios, ofertas de alto lujo, recorridos arquitectónicos lentos.",
        "queries": [
            "felt piano minimal contemporary neoclassical solo",
            "intimate solo cello warm acoustic chamber piece",
            "scandinavian minimal piano strings delicate cinema",
            "soft upright piano warm room tone contemporary classical",
            "modern neoclassical arpeggio piano violin minimal",
            "quiet luxury architectural film score piano cello",
            "chamber string quartet warm minimalist contemporary",
            "french cinema acoustic piano waltz subtle instrumental",
        ],
    },
    {
        "id": "10_ads_safe_boutique_jazz_lounge",
        "name": "Ads-Safe · Authentic Upright Bass & Brushed Jazz Trio",
        "tier": "ADS_SAFE_INSTRUMENTAL",
        "brands_ref": "Vakko Home · Zara Home Holiday · Hotel Boutique (Pauta Pagada)",
        "voiceover_fit": "Excelente cama rítmica cálida para voz en off y ofertas de temporada",
        "use_for": "Campañas de diciembre, showroom tours, pauta pagada con sensación de hotel 5 estrellas.",
        "queries": [
            "acoustic jazz piano trio upright bass brushes warm",
            "french cafe gypsy jazz acoustic guitar subtle instrumental",
            "bossa nova nylon guitar upright bass acoustic trio",
            "late night jazz piano double bass intimate trio",
            "warm rhodes electric piano subtle jazz groove instrumental",
            "parisian hotel lounge acoustic jazz trio instrumental",
            "minimal warm soul guitar bass groove instrumental analog",
            "winter fireplace acoustic jazz piano trio subtle",
        ],
    },
]


def safe_slug(s: str) -> str:
    s = re.sub(r"[^A-Za-z0-9_\- ]+", "", s)
    return re.sub(r"\s+", "_", s.strip())[:52] or "track"


def analyze_audio(mp3_path: Path) -> dict:
    """Measures real BPM, spectral warmth centroid (Hz), groove dynamics, and best entry point."""
    try:
        pr = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(mp3_path)],
            capture_output=True, text=True, timeout=15
        )
        dur = round(float(pr.stdout.strip() or 0), 1)
    except Exception:
        dur = 0.0

    # Decode first 90s to 8kHz mono float32 for fast spectral & rhythmic analysis
    try:
        dec = subprocess.run(
            ["ffmpeg", "-v", "error", "-i", str(mp3_path), "-t", "90", "-ac", "1", "-ar", "8000", "-f", "f32le", "-"],
            capture_output=True, timeout=20
        )
        y = np.frombuffer(dec.stdout, dtype=np.float32)
        if y.size < 16000:
            return {"duration": dur, "est_bpm": 100, "spectral_warmth_hz": 1200, "groove_score": 7.0, "best_start_sec": 15.0}

        # Spectral centroid (warmth — luxury brands stay < 1700 Hz)
        nfft = 4096
        step = 2048
        freqs = np.fft.rfftfreq(nfft, d=1.0 / 8000.0)
        centroids = []
        rms_frames = []
        for pos in range(0, len(y) - nfft, step):
            seg = y[pos:pos + nfft] * np.hanning(nfft)
            mag = np.abs(np.fft.rfft(seg)) + 1e-9
            centroids.append(float(np.sum(freqs * mag) / np.sum(mag)))
            rms_frames.append(float(np.sqrt(np.mean(seg ** 2))))
        warmth_hz = int(round(float(np.median(centroids)))) if centroids else 1200

        # Envelope onset autocorrelation for BPM
        hop = 200  # 40 Hz envelope
        n_env = len(y) // hop
        env = np.sqrt(np.mean(y[:n_env * hop].reshape(n_env, hop) ** 2, axis=1))
        onset = np.maximum(0.0, np.diff(env))
        if onset.size > 80:
            onset_z = onset - np.mean(onset)
            ac = np.correlate(onset_z, onset_z, mode="full")[len(onset_z) - 1:]
            # Search 65–145 BPM -> lag = 40 * 60 / bpm (16..37)
            lo, hi = 16, min(38, len(ac) - 1)
            best_lag = lo + int(np.argmax(ac[lo:hi]))
            est_bpm = int(round(40.0 * 60.0 / best_lag))
            rhythm_clarity = float(ac[best_lag] / (ac[0] + 1e-9))
        else:
            est_bpm, rhythm_clarity = 100, 0.3

        # Find best musical entry point (first strong sustained phrase between 12s and 55s)
        fps_env = 40.0
        win = int(4 * fps_env)
        s0, s1 = int(10 * fps_env), min(int(58 * fps_env), len(env) - win)
        if s1 > s0:
            roll = np.convolve(env, np.ones(win) / win, mode="valid")
            p75 = float(np.percentile(roll[s0:s1], 72))
            cand = np.where(roll[s0:s1] >= p75)[0]
            best_start = round((s0 + (int(cand[0]) if cand.size else 0)) / fps_env, 1)
        else:
            best_start = 15.0

        # Groove/taste score combining rhythmic clarity + warm spectral balance + non-flat dynamics
        warm_bonus = 2.0 if warmth_hz < 1750 else (1.0 if warmth_hz < 2300 else 0.0)
        dyn = float(np.std(env) / (np.mean(env) + 1e-6))
        groove = round(min(10.0, max(5.5, 5.2 + rhythm_clarity * 6.0 + warm_bonus + min(1.5, dyn * 1.4))), 1)
        return {
            "duration": dur,
            "est_bpm": est_bpm,
            "spectral_warmth_hz": warmth_hz,
            "groove_score": groove,
            "best_start_sec": best_start,
        }
    except Exception:
        return {"duration": dur, "est_bpm": 100, "spectral_warmth_hz": 1200, "groove_score": 7.5, "best_start_sec": 15.0}


def download_query(pl: dict, idx: int, query: str) -> dict | None:
    pl_dir = MUSIC_DIR / pl["id"]
    pl_dir.mkdir(parents=True, exist_ok=True)
    # Fetch top 4 search candidates metadata first to reject any banned/long/slop titles
    cmd_meta = [
        "py", "-3.14", "-m", "yt_dlp",
        f"ytsearch4:{query}",
        "--dump-json", "--flat-playlist", "--no-warnings", "--quiet"
    ]
    res = subprocess.run(cmd_meta, capture_output=True, text=True, timeout=35)
    if res.returncode != 0:
        return None
    picked = None
    for line in res.stdout.splitlines():
        if not line.strip():
            continue
        try:
            d = json.loads(line)
        except Exception:
            continue
        title = (d.get("title") or "").strip()
        tl = title.lower()
        dur = float(d.get("duration") or 0)
        if dur < 75 or dur > 480:
            continue
        if any(bw in tl for bw in BANNED_WORDS):
            continue
        picked = d
        break
    if not picked:
        return None

    vid = picked.get("id")
    title = picked.get("title", query)
    url = picked.get("url") or f"https://www.youtube.com/watch?v={vid}"
    if not url.startswith("http"):
        url = f"https://www.youtube.com/watch?v={vid}"

    out_stem = f"{idx:02d}_{vid}_{safe_slug(title)}"
    out_mp3 = pl_dir / f"{out_stem}.mp3"
    if not out_mp3.exists():
        cmd_dl = [
            "py", "-3.14", "-m", "yt_dlp",
            "-x", "--audio-format", "mp3", "--audio-quality", "192K",
            "--no-playlist", "--no-warnings", "--quiet",
            "-o", str(pl_dir / f"{out_stem}.%(ext)s"),
            url,
        ]
        r2 = subprocess.run(cmd_dl, capture_output=True, text=True, timeout=90)
        if r2.returncode != 0 or not out_mp3.exists():
            return None

    metrics = analyze_audio(out_mp3)
    if metrics["duration"] < 65:
        out_mp3.unlink(missing_ok=True)
        return None

    return {
        "playlist_id": pl["id"],
        "playlist_name": pl["name"],
        "tier": pl["tier"],
        "brands_ref": pl["brands_ref"],
        "use_for": pl["use_for"],
        "voiceover_fit": pl["voiceover_fit"],
        "id": vid,
        "title": title,
        "url": url,
        "file_path": str(out_mp3),
        "duration": metrics["duration"],
        "est_bpm": metrics["est_bpm"],
        "spectral_warmth_hz": metrics["spectral_warmth_hz"],
        "groove_score": metrics["groove_score"],
        "best_start_sec": metrics["best_start_sec"],
        "mood_energy": "Warm Cinema" if metrics["spectral_warmth_hz"] < 1500 else "Crisp Editorial",
    }


def main():
    t0 = time.time()
    # 1) Ruthlessly purge old slop folders cleanly
    if MUSIC_DIR.exists():
        for child in MUSIC_DIR.iterdir():
            if child.is_dir():
                shutil.rmtree(child, ignore_errors=True)
    MUSIC_DIR.mkdir(parents=True, exist_ok=True)
    print("[PURGED] Old generic YouTube/Infraction/vlog/phonk music playlists deleted.", flush=True)

    tasks = []
    for pl in PLAYLISTS:
        for idx, q in enumerate(pl["queries"], 1):
            tasks.append((pl, idx, q))

    print(f"[INSTALLING] {len(tasks)} world-class Anatolian & international luxury tracks (8 parallel workers)...", flush=True)
    tracks = []
    seen_ids = set()
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        futs = {ex.submit(download_query, pl, idx, q): (pl["id"], q) for pl, idx, q in tasks}
        for done_i, fut in enumerate(concurrent.futures.as_completed(futs), 1):
            pl_id, q = futs[fut]
            try:
                rec = fut.result()
                if rec and rec["id"] not in seen_ids:
                    seen_ids.add(rec["id"])
                    tracks.append(rec)
                    print(f"  [{done_i:3d}/{len(tasks)}] OK [{pl_id}] {rec['title'][:58]} ({rec['duration']}s, BPM~{rec['est_bpm']}, {rec['spectral_warmth_hz']}Hz)", flush=True)
                else:
                    print(f"  [{done_i:3d}/{len(tasks)}] SKIP [{pl_id}] {q[:48]}", flush=True)
            except Exception as e:
                print(f"  [{done_i:3d}/{len(tasks)}] ERR [{pl_id}] {q[:42]}: {str(e)[:60]}", flush=True)

    tracks.sort(key=lambda x: (x["playlist_id"], Path(x["file_path"]).name))
    pl_meta = [
        {
            "id": p["id"],
            "name": p["name"],
            "tier": p["tier"],
            "brands_ref": p["brands_ref"],
            "use_for": p["use_for"],
            "voiceover_fit": p["voiceover_fit"],
            "count": sum(1 for t in tracks if t["playlist_id"] == p["id"]),
        }
        for p in PLAYLISTS
    ]
    CATALOG_OUT.write_text(json.dumps({"playlists": pl_meta, "tracks": tracks}, ensure_ascii=False, indent=2), encoding="utf-8")
    elapsed = round(time.time() - t0, 1)
    print(f"\n=== WORLD-CLASS MUSIC LIBRARY READY: {len(tracks)} TRACKS ACROSS {len(pl_meta)} PLAYLISTS in {elapsed}s ===", flush=True)
    for pm in pl_meta:
        print(f"  {pm['id']:35s} ({pm['tier']:21s}): {pm['count']:2d} tracks")


if __name__ == "__main__":
    main()
