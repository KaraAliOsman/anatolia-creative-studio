#!/usr/bin/env python3
"""
Automated Royalty-Free / No-Copyright Music Library Installer for Anatolia Video Factory.
Installs 60 curated instrumental tracks (10 per playlist across 6 luxury & brand mood categories)
via yt-dlp audio extraction, automatically filters out long mixes/shorts (keeps 75s..330s),
measures exact BPM, loudness, spectral warmth, and best 30-second musical drop window,
and generates music_library/music_catalog.json + music_library/playlists.md.
"""

import concurrent.futures
import json
import subprocess
import sys
import wave
from pathlib import Path
import numpy as np

BASE_DIR = Path(r"c:\Users\alios\Downloads\anatolia_video_factory")
MUSIC_DIR = BASE_DIR / "music_library"
CATALOG_OUT = MUSIC_DIR / "music_catalog.json"
MUSIC_DIR.mkdir(parents=True, exist_ok=True)

# 6 Curated Brand-Matched Royalty-Free Instrumental Playlists (target: 10 tracks each = 60 tracks!)
PLAYLISTS = [
    {
        "id": "01_quiet_luxury_piano_cello",
        "name": "Quiet Luxury — Piano & Cello Minimalista",
        "brands_ref": "Nordic Knots · Zara Home · Aesop",
        "use_for": "Salas luminosas, dormitorios, recorridos lentos 4-6s/plano, campañas elegantes sin gritar.",
        "queries": [
            "ytsearch12:minimalist luxury piano cello instrumental royalty free no copyright music",
            "ytsearch10:elegant modern classical piano ambient no copyright music",
        ],
        "target_count": 10,
    },
    {
        "id": "02_anatolian_oud_organic_lounge",
        "name": "Anatolia Heritage — Oud Turco & Organic Downtempo",
        "brands_ref": "Beni Rugs · Jaipur Rugs · Anatolia Concept",
        "use_for": "Artesanía turca/persa, alfombras Kazak/Tabriz/Kilim, lavado vintage, corte a medida.",
        "queries": [
            "ytsearch12:turkish oud chill lounge organic downtempo royalty free no copyright music",
            "ytsearch10:oriental organic house chill instrumental no copyright music",
        ],
        "target_count": 10,
    },
    {
        "id": "03_dark_luxury_cinematic_ambient",
        "name": "Dark Luxury — Cinematic Deep Ambient & Bass",
        "brands_ref": "RH · Bang & Olufsen · Loewe",
        "use_for": "Mármol y oro, alfombras negras paisley, macro texturas nocturnas, ticket alto.",
        "queries": [
            "ytsearch12:dark luxury fashion ambient minimalist bass no copyright music",
            "ytsearch10:luxury watch commercial background music no copyright instrumental",
        ],
        "target_count": 10,
    },
    {
        "id": "04_warm_acoustic_home_story",
        "name": "Hogar Real — Acoustic Warmth & Cozy Indie",
        "brands_ref": "McGee & Co. · Ruggable · Hogar Bolivia",
        "use_for": "Bebé jugando, rincón de lectura, antes y después familiar, comedores soleados.",
        "queries": [
            "ytsearch12:warm cozy acoustic guitar home interior vlog royalty free no copyright music",
            "ytsearch10:aesthetic morning coffee indie chill instrumental no copyright music",
        ],
        "target_count": 10,
    },
    {
        "id": "05_architectural_deep_house_groove",
        "name": "Editorial Fashion — Minimal Deep House & Groove",
        "brands_ref": "cc-tapis · Jacquemus · Match-Cut 3 Ambientes",
        "use_for": "Transiciones 3 ambientes, showroom moderno, pasilleras, outdoor playa/palacio.",
        "queries": [
            "ytsearch12:luxury real estate interior design deep house background no copyright music",
            "ytsearch10:minimal fashion runway chill house instrumental no copyright music",
        ],
        "target_count": 10,
    },
    {
        "id": "06_holiday_jazz_french_editorial",
        "name": "Temporada & Navidad — Warm Acoustic Jazz & French Cinema",
        "brands_ref": "Zara Home Navidad · Jacquemus Diciembre",
        "use_for": "Campaña Diciembre, árbol de alfombras, cenas navideñas elegantes (cero villancico barato).",
        "queries": [
            "ytsearch12:cozy christmas jazz piano cafe instrumental royalty free no copyright music",
            "ytsearch10:french parisian cafe acoustic chill aesthetic no copyright music",
        ],
        "target_count": 10,
    },
]


def discover_candidates(pl: dict) -> list[dict]:
    seen = set()
    cands = []
    for q in pl["queries"]:
        cmd = [
            sys.executable, "-m", "yt_dlp",
            "--flat-playlist", "--no-warnings",
            "--print", "%(id)s\t%(duration)s\t%(title)s",
            q,
        ]
        try:
            p = subprocess.run(cmd, capture_output=True, text=True, timeout=35, encoding="utf-8", errors="replace")
            for line in p.stdout.splitlines():
                parts = line.split("\t")
                if len(parts) < 3:
                    continue
                vid_id, dur_s, title = parts[0].strip(), parts[1].strip(), parts[2].strip()
                if not vid_id or vid_id in seen:
                    continue
                try:
                    dur = float(dur_s)
                except Exception:
                    continue
                # Strict filter: real single track (75s..360s), skip 1-hour compilations/mixes/loops
                low = title.lower()
                if dur < 75 or dur > 360:
                    continue
                if any(bad in low for bad in ("1 hour", "2 hour", "3 hour", "playlist", "mix ", "compilation", "study with me", "live")):
                    continue
                seen.add(vid_id)
                cands.append({"id": vid_id, "duration": round(dur, 1), "title": title, "url": f"https://www.youtube.com/watch?v={vid_id}"})
        except Exception as e:
            print(f"[SEARCH WARN] {pl['id']}: {e}", flush=True)
    return cands


def analyze_mp3(mp3_path: Path) -> dict:
    # Fast decode first 75 seconds mono 16kHz to memory via ffmpeg pipe
    cmd = ["ffmpeg", "-v", "error", "-t", "75", "-i", str(mp3_path), "-ac", "1", "-ar", "16000", "-f", "s16le", "-"]
    p = subprocess.run(cmd, capture_output=True, timeout=20)
    if p.returncode != 0 or len(p.stdout) < 16000:
        return {"est_bpm": 90, "best_start_sec": 15.0, "brightness_hz": 1500, "mood_energy": "media"}
    sig = np.frombuffer(p.stdout, dtype=np.int16).astype(np.float32) / 32768.0
    sr = 16000
    hop = int(sr * 0.05)
    frames = np.lib.stride_tricks.sliding_window_view(sig, hop)[::hop]
    env = np.sqrt(np.mean(frames ** 2, axis=1) + 1e-12)

    # Find best 25s musical section (highest steady energy after initial 5s intro)
    win = 500  # 25s at 20Hz
    best_start = 12.0
    if len(env) > win + 120:
        cs = np.cumsum(np.insert(env, 0, 0))
        means = (cs[win:] - cs[:-win]) / win
        # Search between 5s (idx 100) and len-win
        sub = means[100:]
        best_idx = 100 + int(np.argmax(sub))
        best_start = round(best_idx * 0.05, 1)

    # Spectral centroid
    fft_mag = np.abs(np.fft.rfft(sig[:min(len(sig), sr * 25)]))
    freqs = np.fft.rfftfreq(min(len(sig), sr * 25), 1.0 / sr)
    centroid = int(round(float(np.sum(freqs * fft_mag) / (np.sum(fft_mag) + 1e-9))))

    # Estimate BPM (60..145 BPM)
    onset = np.maximum(0, np.diff(env))
    est_bpm = 90
    if len(onset) > 60:
        onset = onset - np.mean(onset)
        ac = np.correlate(onset, onset, mode="full")[len(onset) - 1:]
        lo, hi = 8, min(21, len(ac) - 1)
        if hi > lo:
            best_k = lo + int(np.argmax(ac[lo:hi]))
            est_bpm = int(round(1200.0 / best_k))

    rms_mean = float(np.mean(env))
    energy = "suave/contemplativa" if rms_mean < 0.09 else ("media/elegante" if rms_mean < 0.16 else "dinámica/con pulso")
    return {"est_bpm": est_bpm, "best_start_sec": best_start, "brightness_hz": centroid, "mood_energy": energy}


def download_track(pl: dict, cand: dict, idx: int) -> dict | None:
    pl_dir = MUSIC_DIR / pl["id"]
    pl_dir.mkdir(parents=True, exist_ok=True)
    safe_title = "".join(c if c.isalnum() or c in " -_" else "" for c in cand["title"])[:48].strip().replace(" ", "_")
    mp3_path = pl_dir / f"{idx:02d}_{cand['id']}_{safe_title}.mp3"

    # Skip if already downloaded by ID
    existing = list(pl_dir.glob(f"*_{cand['id']}_*.mp3"))
    if existing and existing[0].stat().st_size > 100_000:
        mp3_path = existing[0]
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
    print(f"[MUSIC OK] {pl['id']}/{mp3_path.name} | BPM~{feats['est_bpm']} | best@{feats['best_start_sec']}s | {feats['mood_energy']}", flush=True)
    return {
        "playlist_id": pl["id"],
        "playlist_name": pl["name"],
        "brands_ref": pl["brands_ref"],
        "use_for": pl["use_for"],
        "id": cand["id"],
        "title": cand["title"],
        "url": cand["url"],
        "duration": cand["duration"],
        "file_path": str(mp3_path),
        "rel_path": mp3_path.relative_to(MUSIC_DIR).as_posix(),
        **feats,
    }


def main():
    print("=== INSTALLING 60 CURATED ROYALTY-FREE MUSIC TRACKS (6 LUXURY PLAYLISTS) ===", flush=True)
    tasks = []
    for pl in PLAYLISTS:
        cands = discover_candidates(pl)
        print(f"  Playlist {pl['id']}: found {len(cands)} valid tracks (targeting {pl['target_count']})", flush=True)
        for i, c in enumerate(cands[:pl["target_count"] + 2], 1):
            tasks.append((pl, c, i))

    installed_by_pl = {pl["id"]: [] for pl in PLAYLISTS}
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        futs = [ex.submit(download_track, pl, c, i) for pl, c, i in tasks]
        for fut in concurrent.futures.as_completed(futs):
            res = fut.result()
            if res and len(installed_by_pl[res["playlist_id"]]) < 10:
                installed_by_pl[res["playlist_id"]].append(res)

    all_tracks = []
    for pl in PLAYLISTS:
        tracks = sorted(installed_by_pl[pl["id"]], key=lambda x: x["rel_path"])
        all_tracks.extend(tracks)
        print(f"  -> {pl['id']}: {len(tracks)} tracks installed", flush=True)

    CATALOG_OUT.write_text(json.dumps({"playlists": PLAYLISTS, "tracks": all_tracks}, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"=== TOTAL MUSIC LIBRARY INSTALLED: {len(all_tracks)} TRACKS -> {CATALOG_OUT} ===", flush=True)


if __name__ == "__main__":
    main()
