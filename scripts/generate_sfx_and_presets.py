#!/usr/bin/env python3
"""
Generates real, royalty-free, studio-crafted SFX (.wav) using NumPy/SciPy
and writes executable FFmpeg color grading & palette presets for Anatolia Video Factory.
"""

import json
import wave
from pathlib import Path
import numpy as np
from scipy.signal import butter, sosfilt

BASE_DIR = Path(r"c:\Users\alios\Downloads\anatolia_video_factory\brand_references")
SFX_DIR = BASE_DIR / "sfx"
PRESETS_DIR = BASE_DIR / "presets"
SFX_DIR.mkdir(parents=True, exist_ok=True)
PRESETS_DIR.mkdir(parents=True, exist_ok=True)

SR = 48000


def save_wav(path: Path, stereo: np.ndarray):
    stereo = np.clip(stereo, -0.98, 0.98)
    pcm = (stereo * 32767.0).astype(np.int16)
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm.tobytes())


def pink_noise(n: int, seed: int) -> np.ndarray:
    rng = np.random.default_rng(seed)
    white = rng.standard_normal(n)
    # 1/f approximation via FFT shaping
    spec = np.fft.rfft(white)
    freqs = np.fft.rfftfreq(n, 1.0 / SR)
    scale = 1.0 / np.maximum(freqs, 20.0) ** 0.55
    shaped = np.fft.irfft(spec * scale, n)
    return shaped / (np.max(np.abs(shaped)) + 1e-9)


def make_whoosh(dur: float, f_low: float, f_high: float, peak_pos: float, gain: float, seed: int) -> np.ndarray:
    n = int(SR * dur)
    t = np.linspace(0, 1, n)
    # Smooth bell envelope
    env = np.where(t < peak_pos, (t / peak_pos) ** 2.2, ((1 - t) / (1 - peak_pos)) ** 2.6)
    nL = pink_noise(n, seed)
    nR = pink_noise(n, seed + 1)
    # Split into low & mid bands and sweep mix with envelope for organic air movement
    sos_low = butter(4, [max(40, f_low), min(12000, f_high * 0.45)], btype="bandpass", fs=SR, output="sos")
    sos_hi = butter(4, [max(80, f_low * 2), min(16000, f_high)], btype="bandpass", fs=SR, output="sos")
    L = (sosfilt(sos_low, nL) * (1.0 - 0.5 * env) + sosfilt(sos_hi, nL) * (0.9 * env)) * env
    R = (sosfilt(sos_low, nR) * (1.0 - 0.5 * env) + sosfilt(sos_hi, nR) * (0.9 * env)) * env
    # Subtle L->R stereo pan
    pan = np.linspace(0.35, 0.65, n)
    stereo = np.stack([L * (1.0 - pan * 0.35), R * (0.65 + pan * 0.35)], axis=1)
    stereo = stereo / (np.max(np.abs(stereo)) + 1e-9) * gain
    return stereo


def make_sub_drop(dur: float = 1.8, f0: float = 68.0, f1: float = 30.0, gain: float = 0.72) -> np.ndarray:
    n = int(SR * dur)
    t = np.linspace(0, dur, n)
    # Exponential pitch glide + warm 2nd harmonic
    freq = f1 + (f0 - f1) * np.exp(-t * 3.8)
    phase = 2 * np.pi * np.cumsum(freq) / SR
    attack = np.minimum(1.0, t / 0.012)
    decay = np.exp(-t * 2.1)
    sig = (np.sin(phase) + 0.18 * np.sin(2 * phase) * np.exp(-t * 5.0)) * attack * decay
    sig = sig / (np.max(np.abs(sig)) + 1e-9) * gain
    return np.stack([sig, sig], axis=1)


def make_text_pop(dur: float = 0.14, gain: float = 0.42) -> np.ndarray:
    n = int(SR * dur)
    t = np.linspace(0, dur, n)
    freq = 480.0 * np.exp(-t * 22.0) + 180.0
    phase = 2 * np.pi * np.cumsum(freq) / SR
    env = np.minimum(1.0, t / 0.004) * np.exp(-t * 38.0)
    sig = np.sin(phase) * env
    sig = sig / (np.max(np.abs(sig)) + 1e-9) * gain
    return np.stack([sig, sig], axis=1)


def make_shimmer(dur: float = 1.6, gain: float = 0.30) -> np.ndarray:
    n = int(SR * dur)
    t = np.linspace(0, dur, n)
    # Warm luxury major-9 chord harmonics (D4, A4, E5, F#5)
    freqs = [293.66, 440.0, 659.25, 739.99, 1174.66]
    L = np.zeros(n)
    R = np.zeros(n)
    for i, f in enumerate(freqs):
        att = np.minimum(1.0, t / (0.04 + i * 0.03))
        dec = np.exp(-t * (1.8 + i * 0.35))
        tone = np.sin(2 * np.pi * f * t) * att * dec * (0.45 / (i + 1))
        L += tone * (0.85 if i % 2 == 0 else 0.55)
        R += tone * (0.55 if i % 2 == 0 else 0.85)
    st = np.stack([L, R], axis=1)
    return st / (np.max(np.abs(st)) + 1e-9) * gain


def make_riser(dur: float = 2.0, gain: float = 0.42) -> np.ndarray:
    n = int(SR * dur)
    t = np.linspace(0, 1, n)
    env = (t ** 2.6) * np.where(t > 0.94, (1 - t) / 0.06, 1.0)
    f = 110.0 + 330.0 * (t ** 2.2)
    ph = 2 * np.pi * np.cumsum(f) / SR
    air = pink_noise(n, 77)
    sos = butter(4, [400, 5500], btype="bandpass", fs=SR, output="sos")
    air_f = sosfilt(sos, air)
    sig = (0.55 * np.sin(ph) + 0.45 * air_f) * env
    sig = sig / (np.max(np.abs(sig)) + 1e-9) * gain
    return np.stack([sig, sig * 0.96], axis=1)


def make_shutter(dur: float = 0.16, gain: float = 0.48) -> np.ndarray:
    n = int(SR * dur)
    t = np.linspace(0, dur, n)
    noise = pink_noise(n, 99)
    sos = butter(4, [900, 6500], btype="bandpass", fs=SR, output="sos")
    f = sosfilt(sos, noise)
    # Double mechanical click (mirror + curtain)
    c1 = np.exp(-((t - 0.012) ** 2) / (2 * 0.004 ** 2))
    c2 = 0.7 * np.exp(-((t - 0.055) ** 2) / (2 * 0.005 ** 2))
    sig = f * (c1 + c2)
    sig = sig / (np.max(np.abs(sig)) + 1e-9) * gain
    return np.stack([sig, sig], axis=1)


def generate_sfx():
    specs = {
        "whoosh_soft_luxury.wav": make_whoosh(0.85, 140, 2600, 0.52, 0.36, 11),
        "whoosh_fast_whip.wav": make_whoosh(0.32, 260, 5800, 0.42, 0.48, 22),
        "fabric_unroll_swell.wav": make_whoosh(1.15, 90, 1400, 0.38, 0.42, 33),
        "sub_drop_obsidian.wav": make_sub_drop(1.7, 66.0, 29.0, 0.65),
        "text_pop_clean.wav": make_text_pop(0.14, 0.38),
        "shimmer_gold_chime.wav": make_shimmer(1.6, 0.28),
        "riser_warm_swell.wav": make_riser(1.9, 0.38),
        "camera_shutter_soft.wav": make_shutter(0.16, 0.44),
    }
    for name, arr in specs.items():
        p = SFX_DIR / name
        save_wav(p, arr)
        print(f"[SFX OK] {name} ({p.stat().st_size // 1024} KB)")


def write_presets():
    presets = {
        "color_grades": {
            "nordic_chiaroscuro": {
                "brand_ref": "Nordic Knots",
                "mood": "Calidez escandinava sobria, sombras profundas con maderas cálidas y blancos crema suaves.",
                "ffmpeg_vf": "eq=contrast=1.06:brightness=-0.02:saturation=0.92:gamma=0.98,colorbalance=rs=0.03:gs=0.01:bs=-0.03:rm=0.02:bm=-0.02:rh=0.02:bh=-0.01,noise=alls=4:allf=t+u",
                "palette": {"bg": "#1A1817", "surface": "#F7F7F7", "text": "#FFFFFF", "accent": "#D4AF68", "secondary": "#5B2525"},
            },
            "zara_golden_editorial": {
                "brand_ref": "Zara Home + McGee & Co.",
                "mood": "Luz dorada de revista europea, negros ligeramente levantados y grano fino cinematográfico.",
                "ffmpeg_vf": "eq=contrast=1.03:brightness=0.01:saturation=0.96:gamma=1.02,colorbalance=rs=0.04:gs=0.02:bs=-0.04:rh=0.04:gh=0.02:bh=-0.03,noise=alls=5:allf=t+u",
                "palette": {"bg": "#23221E", "surface": "#F8F7F3", "text": "#FFFFFF", "accent": "#C2BCAC", "secondary": "#CA462A"},
            },
            "ruggable_crisp_daylight": {
                "brand_ref": "Ruggable",
                "mood": "Luz natural limpia, blancos fieles, micro-contraste nítido para máximo CTR en anuncios.",
                "ffmpeg_vf": "eq=contrast=1.08:brightness=0.02:saturation=1.06:gamma=1.01,unsharp=5:5:0.45:5:5:0.0",
                "palette": {"bg": "#1A1817", "surface": "#F6F4EF", "text": "#FFFFFF", "accent": "#934B32", "secondary": "#657567"},
            },
            "rh_dark_luxury": {
                "brand_ref": "RH + Bang & Olufsen",
                "mood": "Obsidiana profunda, reflejos dorados realzados, alto contraste nocturno de ticket alto.",
                "ffmpeg_vf": "eq=contrast=1.14:brightness=-0.05:saturation=0.90:gamma=0.94,colorbalance=rs=0.02:bs=-0.02:rh=0.05:gh=0.03:bh=-0.04,vignette=PI/5",
                "palette": {"bg": "#121110", "surface": "#191817", "text": "#FCFAEE", "accent": "#D4AF68", "secondary": "#ACA69F"},
            },
            "cctapis_gallery_rich": {
                "brand_ref": "cc-tapis + Loewe",
                "mood": "Colores de galería saturados y fieles (rojo carmesí, esmeralda, turquesa, terracota) con blancos limpios.",
                "ffmpeg_vf": "eq=contrast=1.10:brightness=0.00:saturation=1.16:gamma=0.99,unsharp=5:5:0.5:5:5:0.0",
                "palette": {"bg": "#000000", "surface": "#F0F0F0", "text": "#FFFFFF", "accent": "#8E0000", "secondary": "#F2CA56"},
            },
            "jaipur_warm_heritage": {
                "brand_ref": "Jaipur Rugs + Beni Rugs",
                "mood": "Calidez artesanal ámbar/terracota con riqueza en tonos rojos, índigo y lana cruda.",
                "ffmpeg_vf": "eq=contrast=1.07:brightness=-0.01:saturation=1.08:gamma=0.98,colorbalance=rs=0.05:gs=0.01:bs=-0.04:rm=0.03:bm=-0.02,vignette=PI/6",
                "palette": {"bg": "#1A1412", "surface": "#F1EEE8", "text": "#FFFFFF", "accent": "#D4AF68", "secondary": "#453820"},
            },
        },
        "color_combinations_for_ads": [
            {"id": "combo_01_obsidian_gold", "name": "Obsidiana & Oro Champán", "ref": "RH / Nordic Knots / B&O", "bg": "#141312", "card": "#1F1D1B", "text": "#FCFAEE", "accent": "#D4AF68", "use": "Dark Luxury, Mármol & Oro, Colección Premium"},
            {"id": "combo_02_linen_terracotta", "name": "Lino Crudo & Terracota", "ref": "Ruggable / McGee & Co.", "bg": "#F6F4EF", "card": "#EBE8DD", "text": "#1A1817", "accent": "#934B32", "use": "Anuncios de conversión, 2x1, Guías prácticas"},
            {"id": "combo_03_wool_olive", "name": "Lana Cruda & Bronce Oliva", "ref": "Beni Rugs / Nanimarquina", "bg": "#F1EEE8", "card": "#E7E1D5", "text": "#0A0A0A", "accent": "#453820", "use": "Artesanía, fibras naturales, corte a medida"},
            {"id": "combo_04_gallery_crimson", "name": "Galería Carmesí & Azafrán", "ref": "cc-tapis / Loewe", "bg": "#0C0C0C", "card": "#8E0000", "text": "#FFFFFF", "accent": "#F2CA56", "use": "Anti-Beige, Kazak, Persa Tabriz, Subtítulos cine"},
            {"id": "combo_05_emerald_ivory", "name": "Esmeralda & Marfil Festivo", "ref": "Zara Home / cc-tapis", "bg": "#0D3B2A", "card": "#0D613E", "text": "#F8F7F3", "accent": "#EEC67F", "use": "Campaña Navidad / Diciembre sin cliché rojo barato"},
            {"id": "combo_06_stone_sage", "name": "Piedra Cálida & Verde Salvia", "ref": "Nanimarquina / Ruggable", "bg": "#ECEAE2", "card": "#DCE0D8", "text": "#23221E", "accent": "#657567", "use": "Nórdico, pelo alto, dormitorios relajantes"},
            {"id": "combo_07_jaipur_sale", "name": "Ébano Cálido & Blanco Puro", "ref": "Jaipur Rugs SALE", "bg": "#151210", "card": "#261F1C", "text": "#FFFFFF", "accent": "#D4AF68", "use": "Descuentos 30–60% OFF elegantes sin badges"},
            {"id": "combo_08_sun_ochre_sky", "name": "Ocre Mediterráneo & Tiza", "ref": "Jacquemus", "bg": "#F7F4EC", "card": "#E9DFC8", "text": "#121212", "accent": "#B86B35", "use": "Editorial Outdoor (playa, palacio, parque)"},
        ],
    }
    out = PRESETS_DIR / "color_grades.json"
    out.write_text(json.dumps(presets, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[PRESETS OK] {out}")


if __name__ == "__main__":
    generate_sfx()
    write_presets()
