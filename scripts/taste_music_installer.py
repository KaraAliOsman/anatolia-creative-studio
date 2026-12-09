#!/usr/bin/env python3
"""
High-Taste Editorial & Commercial Music Installer for Anatolia Concept.
Replaces amateur/cheesy/sad vlog music with 8 curated, agency-grade luxury & commercial playlists:
  01_fashion_house_runway       (Vogue / Architectural Digest / Luxury Real Estate Deep House)
  02_anatolian_organic_house    (Modern Turkish / Istanbul Sunset Organic House & Ethnic Groove)
  03_editorial_neosoul_rhodes   (Warm Neo-Soul / Rhodes Lounge — ideal under commercial voiceovers)
  04_dark_luxury_minimal_pulse  (Loewe / B&O / RH Sleek Dark Minimal Electronic WITH groove)
  05_modern_cinematic_pulse     (Modern Minimalist Strings/Piano WITH rhythmic pulse — zero sad crying)
  06_french_bossa_chic          (Jacquemus / Zara Home French Touch, Bossa & Acoustic Groove)
  07_dtc_commercial_groove      (Ruggable / Offer Ads — Clean Nu-Disco, Funky Bass & Upbeat Chic)
  08_december_hotel_jazz        (Upscale Hotel Lobby Jazz & Warm Winter Lounge)

Filters strictly against amateur/depressing/cheesy keywords and measures BPM, spectral warmth,
and optimal 30s drop window for every track.
"""

import concurrent.futures
import json
import shutil
import subprocess
import sys
from pathlib import Path
import numpy as np

BASE_DIR = Path(r"c:\Users\alios\Downloads\anatolia_video_factory")
MUSIC_DIR = BASE_DIR / "music_library_pro"
CATALOG_OUT = MUSIC_DIR / "music_catalog.json"
OLD_MUSIC_DIR = BASE_DIR / "music_library"
MUSIC_DIR.mkdir(parents=True, exist_ok=True)

BANNED_WORDS = (
    "1 hour", "2 hour", "3 hour", "playlist", "compilation", "mix ", "live",
    "sad ", "crying", "depress", "sleep", "meditation", "study with me",
    "corporate business", "ukulele", "clapping", "epic trailer", "ticking tension",
    "cinematic epic", "dramatic", "motivational", "happy ukulele", "kids",
)

PLAYLISTS = [
    {
        "id": "01_fashion_house_runway",
        "name": "Fashion & Architecture — Luxury Deep House",
        "brands_ref": "Nordic Knots · Architectural Digest · Vogue",
        "use_for": "Tours dinámicos de salas, lanzamientos de colección, anuncios con estilo moderno y limpio.",
        "voiceover_fit": "Excelente (pulso limpio 118-124 BPM, ideal con ducking)",
        "queries": [
            "ytsearch15:Infraction fashion deep house no copyright music",
            "ytsearch15:MokkaMusic fashion luxury deep house no copyright",
            "ytsearch12:luxury real estate minimal deep house instrumental royalty free",
        ],
        "target_count": 10,
    },
    {
        "id": "02_anatolian_organic_house",
        "name": "Anatolia Modern — Organic House & Istanbul Groove",
        "brands_ref": "Beni Rugs · Jaipur Rugs · Anatolia Concept",
        "use_for": "Alfombras turcas/persas con energía moderna (NO aburrida), artesanía, color Anti-Beige.",
        "voiceover_fit": "Muy buena (ritmo orgánico 108-120 BPM con identidad turca)",
        "queries": [
            "ytsearch15:oriental organic house instrumental no copyright music",
            "ytsearch15:middle eastern deep house oud beat no copyright",
            "ytsearch12:afro organic house chill groove instrumental royalty free",
        ],
        "target_count": 10,
    },
    {
        "id": "03_editorial_neosoul_rhodes",
        "name": "Boutique Warmth — Neo-Soul & Smooth Rhodes",
        "brands_ref": "Zara Home · McGee & Co. · Aesop",
        "use_for": "LA MEJOR BASE PARA VOZ EN OFF PUBLICITARIA cálida, hogar real, dormitorios, asesoría.",
        "voiceover_fit": "10/10 — Frecuencias cálidas que dejan brillar cualquier locución",
        "queries": [
            "ytsearch15:lukrembo OR massobeats chill aesthetic jazzhop instrumental no copyright",
            "ytsearch15:smooth neo soul rhodes instrumental beat no copyright music",
            "ytsearch12:luxury boutique lounge chillhop instrumental royalty free",
        ],
        "target_count": 10,
    },
    {
        "id": "04_dark_luxury_minimal_pulse",
        "name": "Dark Luxury — Sleek Minimal Electronic Pulse",
        "brands_ref": "RH · Bang & Olufsen · Loewe",
        "use_for": "Mármol y oro, alfombras negras paisley, macros de lujo con actitud (con pulso, cero somnolencia).",
        "voiceover_fit": "Excelente para voz grave/sobria de ticket alto",
        "queries": [
            "ytsearch15:Infraction dark fashion minimal electronic no copyright",
            "ytsearch15:luxury car watch commercial dark beat no copyright instrumental",
            "ytsearch12:minimal dark tech fashion runway beat royalty free",
        ],
        "target_count": 9,
    },
    {
        "id": "05_modern_cinematic_pulse",
        "name": "Modern Editorial — Contemporary Piano & Strings With Pulse",
        "brands_ref": "Nanimarquina · Nordic Knots · Documental",
        "use_for": "Historia de marca, procesos de corte a medida/lavado, piezas elegantes con movimiento.",
        "voiceover_fit": "Excelente para storytelling de marca y voz íntima",
        "queries": [
            "ytsearch15:modern neoclassical minimalist piano strings pulse royalty free",
            "ytsearch12:inspiring minimal piano cello commercial background no copyright",
            "ytsearch12:nordic ambient electronic piano groove royalty free",
        ],
        "target_count": 8,
    },
    {
        "id": "06_french_bossa_chic",
        "name": "European Chic — French Touch & Modern Bossa",
        "brands_ref": "Jacquemus · Zara Home · Outdoor Editorial",
        "use_for": "Reels en playa, palacio, parque, mañanas soleadas, estilo europeo fresco.",
        "voiceover_fit": "Muy buena para tono cercano y aspiracional",
        "queries": [
            "ytsearch15:modern bossa nova lounge instrumental no copyright music",
            "ytsearch15:french chill house acoustic aesthetic no copyright music",
            "ytsearch12:parisian chic cafe jazz guitar instrumental royalty free",
        ],
        "target_count": 8,
    },
    {
        "id": "07_dtc_commercial_groove",
        "name": "Performance & Ofertas — Clean Nu-Disco & Chic Funk",
        "brands_ref": "Ruggable · Anuncios de Descuento & Promo",
        "use_for": "ANUNCIOS DE DESCUENTOS Y OFERTAS (30%-50% OFF, 2x1, Black Friday) con energía elegante y alta conversión.",
        "voiceover_fit": "10/10 para voz comercial dinámica y cortes al beat",
        "queries": [
            "ytsearch15:Infraction upbeat fashion nu disco commercial no copyright",
            "ytsearch15:MokkaMusic stylish funk commercial background no copyright",
            "ytsearch12:stylish upbeat retail fashion commercial music royalty free",
        ],
        "target_count": 10,
    },
    {
        "id": "08_december_hotel_jazz",
        "name": "Diciembre & Navidad — Luxury Hotel Jazz Lounge",
        "brands_ref": "Zara Home Holiday · 5-Star Hotel Lobby",
        "use_for": "Campañas navideñas sofisticadas y fin de año sin villancicos baratos.",
        "voiceover_fit": "Excelente para promociones navideñas elegantes",
        "queries": [
            "ytsearch15:smooth jazz trio piano bass lounge instrumental no copyright",
            "ytsearch15:cozy luxury winter jazz piano instrumental royalty free",
            "ytsearch12:warm cafe jazz instrumental short no copyright",
        ],
        "target_count": 8,
    },
]


def discover_candidates(pl: dict) -> list[dict]:
    seen = set()
    cands = []
    for q in pl["queries"]:
        cmd = [
            sys.executable, "-m", "yt_dlp",
            "--flat-playlist", "--no-warnings",
            "--print", "%(id)s\t%(duration)s\t%(title)s\t%(uploader)s",
            q,
        ]
        try:
            p = subprocess.run(cmd, capture_output=True, text=True, timeout=35, encoding="utf-8", errors="replace")
            for line in p.stdout.splitlines():
                parts = line.split("\t")
                if len(parts) < 3:
                    continue
                vid_id, dur_s, title = parts[0].strip(), parts[1].strip(), parts[2].strip()
                uploader = parts[3].strip() if len(parts) > 3 else ""
                if not vid_id or vid_id in seen:
                    continue
                try:
                    dur = float(dur_s)
                except Exception:
                    continue
                low = (title + " " + uploader).lower()
                if dur < 75 or dur > 300:
                    continue
                if any(bad in low for bad in BANNED_WORDS):
                    continue
                seen.add(vid_id)
                cands.append({
                    "id": vid_id,
                    "duration": round(dur, 1),
                    "title": title,
                    "uploader": uploader,
                    "url": f"https://www.youtube.com/watch?v={vid_id}",
                })
        except Exception as e:
            print(f"[SEARCH WARN] {pl['id']}: {e}", flush=True)
    return cands


def analyze_mp3(mp3_path: Path) -> dict:
    cmd = ["ffmpeg", "-v", "error", "-t", "80", "-i", str(mp3_path), "-ac", "1", "-ar", "16000", "-f", "s16le", "-"]
    p = subprocess.run(cmd, capture_output=True, timeout=20)
    if p.returncode != 0 or len(p.stdout) < 16000:
        return {"est_bpm": 100, "best_start_sec": 15.0, "brightness_hz": 1600, "groove_score": 5.0, "mood_energy": "media"}
    sig = np.frombuffer(p.stdout, dtype=np.int16).astype(np.float32) / 32768.0
    sr = 16000
    hop = int(sr * 0.05)
    frames = np.lib.stride_tricks.sliding_window_view(sig, hop)[::hop]
    env = np.sqrt(np.mean(frames ** 2, axis=1) + 1e-12)

    # Best 25s musical section after intro (8s..55s)
    win = 500
    best_start = 15.0
    if len(env) > win + 160:
        cs = np.cumsum(np.insert(env, 0, 0))
        means = (cs[win:] - cs[:-win]) / win
        sub = means[160:]
        best_idx = 160 + int(np.argmax(sub))
        best_start = round(best_idx * 0.05, 1)

    fft_mag = np.abs(np.fft.rfft(sig[:min(len(sig), sr * 25)]))
    freqs = np.fft.rfftfreq(min(len(sig), sr * 25), 1.0 / sr)
    centroid = int(round(float(np.sum(freqs * fft_mag) / (np.sum(fft_mag) + 1e-9))))

    # Beat/groove regularity (higher autocorrelation peak = tighter, more commercial groove!)
    onset = np.maximum(0, np.diff(env))
    est_bpm = 100
    groove_score = 5.0
    if len(onset) > 80:
        onset = onset - np.mean(onset)
        denom = float(np.sum(onset ** 2) + 1e-9)
        ac = np.correlate(onset, onset, mode="full")[len(onset) - 1:] / denom
        lo, hi = 8, min(20, len(ac) - 1)  # 63..150 BPM
        if hi > lo:
            best_k = lo + int(np.argmax(ac[lo:hi]))
            est_bpm = int(round(1200.0 / best_k))
            groove_score = round(min(10.0, max(1.0, float(ac[best_k]) * 18.0)), 1)

    rms_mean = float(np.mean(env))
    energy = "suave/editorial" if rms_mean < 0.11 else ("media/con pulso" if rms_mean < 0.18 else "enérgica/comercial")
    return {
        "est_bpm": est_bpm,
        "best_start_sec": best_start,
        "brightness_hz": centroid,
        "groove_score": groove_score,
        "mood_energy": energy,
    }


def download_track(pl: dict, cand: dict, idx: int) -> dict | None:
    pl_dir = MUSIC_DIR / pl["id"]
    pl_dir.mkdir(parents=True, exist_ok=True)
    safe = "".join(c if c.isalnum() or c in " -_" else "" for c in cand["title"])[:46].strip().replace(" ", "_")
    mp3_path = pl_dir / f"{idx:02d}_{cand['id']}_{safe}.mp3"

    # Reuse if already present in new or old music dir
    existing = list(pl_dir.glob(f"*_{cand['id']}_*.mp3"))
    if existing and existing[0].stat().st_size > 100_000:
        mp3_path = existing[0]
    else:
        old_hits = list(OLD_MUSIC_DIR.rglob(f"*_{cand['id']}_*.mp3")) if OLD_MUSIC_DIR.exists() else []
        if old_hits and old_hits[0].stat().st_size > 100_000:
            shutil.copy2(old_hits[0], mp3_path)
        else:
            cmd = [
                sys.executable, "-m", "yt_dlp",
                "--no-warnings", "--no-playlist",
                "-x", "--audio-format", "mp3", "--audio-quality", "192K",
                "--socket-timeout", "20", "--retries", "2",
                "-o", str(mp3_path.with_suffix(".%(ext)s")),
                cand["url"],
            ]
            try:
                subprocess.run(cmd, capture_output=True, text=True, timeout=65, encoding="utf-8", errors="replace")
            except Exception:
                return None

    if not mp3_path.exists() or mp3_path.stat().st_size < 100_000:
        return None

    feats = analyze_mp3(mp3_path)
    print(
        f"[TASTE OK] {pl['id']}/{mp3_path.name[:42]:42} | BPM~{feats['est_bpm']:3} | groove={feats['groove_score']:4} | {feats['mood_energy']}",
        flush=True,
    )
    return {
        "playlist_id": pl["id"],
        "playlist_name": pl["name"],
        "brands_ref": pl["brands_ref"],
        "use_for": pl["use_for"],
        "voiceover_fit": pl["voiceover_fit"],
        "id": cand["id"],
        "title": cand["title"],
        "uploader": cand.get("uploader", ""),
        "url": cand["url"],
        "duration": cand["duration"],
        "file_path": str(mp3_path),
        "rel_path": mp3_path.relative_to(MUSIC_DIR).as_posix(),
        **feats,
    }


def main():
    print("=== INSTALLING 70+ HIGH-TASTE EDITORIAL & COMMERCIAL MUSIC TRACKS (8 PLAYLISTS) ===", flush=True)
    tasks = []
    global_seen = set()
    for pl in PLAYLISTS:
        cands = [c for c in discover_candidates(pl) if c["id"] not in global_seen]
        for c in cands[:pl["target_count"] + 3]:
            global_seen.add(c["id"])
        print(f"  {pl['id']}: {len(cands)} clean candidates (target {pl['target_count']})", flush=True)
        for i, c in enumerate(cands[:pl["target_count"] + 2], 1):
            tasks.append((pl, c, i))

    installed = {pl["id"]: [] for pl in PLAYLISTS}
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        futs = [ex.submit(download_track, pl, c, i) for pl, c, i in tasks]
        for fut in concurrent.futures.as_completed(futs):
            res = fut.result()
            if res and len(installed[res["playlist_id"]]) < next(p["target_count"] for p in PLAYLISTS if p["id"] == res["playlist_id"]):
                installed[res["playlist_id"]].append(res)

    all_tracks = []
    for pl in PLAYLISTS:
        trks = sorted(installed[pl["id"]], key=lambda x: (-x["groove_score"], x["rel_path"]))
        all_tracks.extend(trks)
        print(f"  -> {pl['id']}: {len(trks)} tracks installed", flush=True)

    CATALOG_OUT.write_text(json.dumps({"playlists": PLAYLISTS, "tracks": all_tracks}, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"=== HIGH-TASTE MUSIC LIBRARY READY: {len(all_tracks)} TRACKS -> {CATALOG_OUT} ===", flush=True)


if __name__ == "__main__":
    main()
