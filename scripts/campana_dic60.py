#!/usr/bin/env python3
"""
Campaña "Hasta 60% · 15 al 31 de diciembre" — pieza C60 "En diciembre la casa se llena" (9:16, 1080x1920, 30 fps, 29 s).

Dirección (tomada de las referencias en brand_references/benchmark_sheets_16):
  - Nanimarquina / Zara Home: imagen real, cero gráficos, texto pequeño y limpio, mucho aire.
  - Nordic Knots: un solo gesto tipográfico, texto en mayúsculas apenas girado sobre negro.
  - cc-tapis: la voz manda; subtítulos sobrios en una sans, sin cajas ni sombras duras.
Sin tarjetas, sin dorados, sin íconos, sin calendario. Solo voz, imagen y una tipografía.

Solo para cuentas oficiales de Bolivia (aparecen personas). No usa material de tt_anatoliaconcept.

Uso:
  py -3.14 scripts/campana_dic60.py --store cbba          # render
  py -3.14 scripts/campana_dic60.py --store sc --snap     # fotogramas de control
  py -3.14 scripts/campana_dic60.py --store all

Física: clips a velocidad nativa (24-30 fps -> 30 fps duplicando cuadros, sin setpts). Cámara lenta solo en 60 fps reales.
Voz: campaign/vo/C_01..C_06 (.mp3/.wav/.m4a) se colocan en los tiempos de VO y la música baja sola debajo.
Salida: renders/campana_60/<tienda>/C60__<tienda>.mp4
"""
import argparse
import hashlib
import importlib.util
import os
import shutil
import subprocess
from pathlib import Path

PROJ = Path(__file__).resolve().parent.parent
ENG = PROJ / "engine"
_spec = importlib.util.spec_from_file_location("engine", ENG / "engine.py")
engine = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(engine)

RAW = PROJ / "raw"
OUT = PROJ / "renders" / "campana_60"
VO_DIR = PROJ / "campaign" / "vo"
MUSIC = PROJ / "music_library_pro" / "08_december_hotel_jazz" / "13_mOsTuyqtAy8_MoonRise_-_Luxury_Hotel_Lobby_Music_Instrument.mp3"
M_START = 1.0

# (clave, desde, hasta, velocidad, duración en pantalla)  — None = negro
SHOTS = [
    ("fb_anatoliaconcept_lp/1053169369672448", 0.5, 4.15, 1.0, 3.6),   # La Paz: la puerta se abre
    ("fb_anatoliaconcept_lp/1053169369672448", 5.4, 8.65, 1.0, 3.2),   # entra: persa en el recibidor
    ("fb_anatoliabolivia/815567013612406", 3.0, 4.55, 0.5, 3.0),       # comedor, 60 fps reales -> lenta
    ("fb_AnatoliaconceptSC/1480658350465544", 3.0, 6.85, 1.0, 3.8),    # bebé gateando sobre la alfombra
    ("fb_AnatoliaconceptSC/1480658350465544", 34.8, 37.65, 1.0, 2.8),  # se ríe y se lanza
    ("ig_anatolia_santacruz/DchOCM2J4vE", 2.8, 5.65, 1.0, 2.8),        # textura -> dormitorio
    (None, 0, 0, 1.0, 3.4),                                             # HASTA 60%
    ("ig_anatolia_santacruz/DYYBht0pD4j", 0.3, 3.15, 1.0, 2.8),        # sala con árbol, fechas
    (None, 0, 0, 1.0, 3.6),                                             # logo
]

VO = [  # archivo, segundo, texto (guion definitivo)
    ("C_01", 0.4, "En diciembre, la casa se llena."),
    ("C_02", 10.0, "Y alguien, como cada año, termina en el piso."),
    ("C_03", 16.6, "Que sea sobre algo lindo."),
    ("C_04", 19.4, "Alfombras turcas y persas, hasta sesenta por ciento."),
    ("C_05", 22.8, "Del quince al treinta y uno de diciembre."),
    ("C_06", 25.8, "Anatolia Concept."),
]
# subtítulos en pantalla (2 frases; la oferta y las fechas van aparte): (desde, hasta, texto)
CAPS = [
    (0.0, 3.4, "En diciembre,<br />la casa se llena."),
    (10.0, 13.6, "Y alguien, como cada año,<br />termina en el piso."),
]

FONTS = """
  @font-face { font-family: "Inst"; src: url("assets/fonts/InstrumentSans-Medium.ttf"); font-weight: 500; }
  @font-face { font-family: "Inst"; src: url("assets/fonts/InstrumentSans-SemiBold.ttf"); font-weight: 600; }
"""


def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def prep(key, a, b, speed):
    src = RAW / (key + ".mp4")
    w, h, fps, dur = engine.probe(src)
    if speed != 1.0 and fps < 50:
        raise SystemExit(f"FÍSICA: {key} es de {fps:.0f} fps; no se ralentiza")
    b = min(b, dur - 0.02)
    name = hashlib.md5(f"{key}|{a:.3f}|{b:.3f}|{speed}|c60film".encode()).hexdigest()[:12] + ".mp4"
    out = ENG / "assets" / "clips" / name
    if not out.exists():
        pre = f"setpts={1 / speed:.4f}*PTS," if speed != 1.0 else ""
        sharpen = ",unsharp=5:5:0.35" if w < 1000 else ""
        # look cálido y contenido, negros suaves (película), sin viñeta
        look = "eq=contrast=1.03:saturation=0.9:gamma=0.98,colorbalance=rs=0.025:gs=0.008:bs=-0.03:rh=0.015:bh=-0.02,curves=all='0/0.035 1/0.97'"
        vf = f"{pre}scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920{sharpen},fps=30,{look},format=yuv420p"
        tmp = out.with_name(out.stem + ".tmp.mp4")
        r = run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{a}", "-t", f"{b - a:.3f}", "-i", str(src), "-an",
                 "-vf", vf, "-c:v", "libx264", "-crf", "16", "-preset", "medium", str(tmp)])
        if r.returncode:
            raise SystemExit(f"ffmpeg {key}: {r.stderr[-400:]}")
        os.replace(tmp, out)
    L = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(out)]).stdout)
    sc = run(["ffmpeg", "-nostdin", "-i", str(out), "-vf", "select='gt(scene,0.3)',showinfo", "-f", "null", "-"]).stderr
    cuts = [float(l.split("pts_time:")[1].split()[0]) for l in sc.splitlines() if "pts_time:" in l]
    if [c for c in cuts if 0.1 < c < L - 0.1]:
        print(f"  AVISO corte interno en {key} {a}-{b}")
    return name, L


def mix(sid, total):
    vo = []
    for f, at, _ in VO:
        for ext in (".mp3", ".wav", ".m4a"):
            p = VO_DIR / (f + ext)
            if p.exists():
                vo.append((p, at))
                break
    out = ENG / "assets" / "audio" / f"{sid}.m4a"
    ins = ["-ss", f"{M_START}", "-t", f"{total + 0.2:.3f}", "-i", str(MUSIC)]
    fc = f"[0:a]aresample=48000,volume=0dB,afade=t=in:d=0.6,afade=t=out:st={total - 2.5:.3f}:d=2.5[m]"
    last = "[m]"
    if vo:
        for f, _ in vo:
            ins += ["-i", str(f)]
        fc += ";" + ";".join(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={int(at * 1000)}|{int(at * 1000)},apad[v{i}]"
                             for i, (_, at) in enumerate(vo, start=1))
        fc += ";" + "".join(f"[v{i}]" for i in range(1, len(vo) + 1)) + f"amix=inputs={len(vo)}:normalize=0[vo]"
        # música -9 dB bajo cada frase (regla del cliente), con rampas de 0,2 s
        spans = []
        for f, at in vo:
            d = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)]).stdout)
            spans.append((at - 0.15, at + d + 0.25))
        C = "\\,"  # coma escapada para el filtergraph de ffmpeg
        ramps = [f"clip(min((t-{a - 0.2:.2f})/0.2{C}({b + 0.2:.2f}-t)/0.2){C}0{C}1)" for a, b in spans]
        duck = ramps[0]
        for r in ramps[1:]:
            duck = f"max({duck}{C}{r})"
        fc = fc.replace("[m]", "[m0]", 1) + f";[m0]volume='1-0.645*{duck}':eval=frame[m]"
        fc += ";[m][vo]amix=inputs=2:normalize=0[mx]"
        last = "[mx]"
    fc += f";{last}atrim=0:{total:.3f},loudnorm=I=-14:TP=-1.5:LRA=11[out]"
    r = run(["ffmpeg", "-nostdin", "-v", "error", "-y", *ins, "-filter_complex", fc, "-map", "[out]", "-ac", "2", "-ar", "48000",
             "-c:a", "aac", "-b:a", "256k", str(out)])
    if r.returncode:
        raise SystemExit("audio: " + r.stderr[-600:])
    return out.name, len(vo)


PAGE = """<!doctype html>
<html lang="es"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
@@FONTS@@
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { width: 1080px; height: 1920px; overflow: hidden; background: #000; }
#root { position: relative; width: 1080px; height: 1920px; overflow: hidden; background: #000; }
.cam { position: absolute; inset: 0; overflow: hidden; }
.cam video { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }
.o { position: absolute; z-index: 60; opacity: 0; color: #fff; font-family: Inst; }
.cap { left: 90px; right: 90px; top: 1290px; text-align: center; font-weight: 500; font-size: 54px; line-height: 1.22;
       letter-spacing: -0.005em; text-shadow: 0 1px 3px rgba(0,0,0,.38), 0 2px 26px rgba(0,0,0,.55); }
#offer { left: 0; right: 0; top: 820px; transform: rotate(-3.5deg); transform-origin: 50% 50%; }
#offer .a { text-align: center; font-weight: 600; font-size: 124px; letter-spacing: -0.015em; line-height: 1; }
#offer .b { margin: 26px 0 0 520px; font-weight: 600; font-size: 32px; letter-spacing: .04em; line-height: 1.25; }
#dates { left: 0; right: 0; top: 1300px; text-align: center; font-weight: 500; font-size: 58px; letter-spacing: -0.005em;
         text-shadow: 0 1px 3px rgba(0,0,0,.38), 0 2px 26px rgba(0,0,0,.55); }
#logo { left: 50%; top: 700px; width: 560px; margin-left: -280px; }
#logo img { display: block; width: 560px; height: auto; }
#addr { left: 0; right: 0; top: 1170px; text-align: center; font-weight: 500; font-size: 34px; color: rgba(255,255,255,.78); line-height: 1.45; }
#foot { left: 0; right: 0; top: 1560px; text-align: center; font-weight: 500; font-size: 28px; color: rgba(255,255,255,.5); }
</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="@@TOTAL@@" data-width="1080" data-height="1920" data-fps="30">
@@SHOTS@@
@@OVER@@
<audio id="mix" src="assets/audio/@@AUDIO@@" data-start="0" data-duration="@@TOTAL@@" data-track-index="5" data-volume="1.0"></audio>
</div>
<script>
(function () {
  const tl = gsap.timeline({ paused: true });
@@JS@@
  window.__timelines["main"] = tl;
})();
</script>
</body></html>
"""


def build(store):
    st = engine.STORES[store]
    sid = f"C60_{store}"
    html, js, t, at = [], [], 0.0, []
    for z, (k, a, b, sp, d) in enumerate(SHOTS, start=1):
        at.append(round(t, 3))
        if k:
            name, L = prep(k, a, b, sp)
            dd = round(min(L - 0.04, d), 3)
            html.append(f'<div class="cam" style="z-index:{z}"><video id="s{z:02d}" src="assets/clips/{name}" data-start="{t:.3f}" '
                        f'data-duration="{dd}" data-media-start="0" data-track-index="1" muted playsinline></video></div>')
        t += d
    total = round(t, 3)
    over = [f'<div class="o cap" id="c{i}">{txt}</div>' for i, (_, _, txt) in enumerate(CAPS)]
    for i, (a, b, _) in enumerate(CAPS):
        js.append(f'  tl.to("#c{i}", {{ opacity: 1, duration: 0.18, ease: "none" }}, {a:.3f}); tl.to("#c{i}", {{ opacity: 0, duration: 0.18, ease: "none" }}, {b - 0.18:.3f});')
    o0, d0, e0 = at[6], at[7], at[8]
    over.append('<div class="o" id="offer"><div class="a">HASTA 60%</div><div class="b">ALFOMBRAS TURCAS<br />Y PERSAS</div></div>')
    js += [f'  tl.set("#offer", {{ opacity: 1 }}, {o0 + 0.25:.3f}); tl.set("#offer .b", {{ opacity: 0 }}, {o0 + 0.25:.3f});',
           f'  tl.set("#offer .b", {{ opacity: 1 }}, {o0 + 0.95:.3f}); tl.set("#offer", {{ opacity: 0 }}, {d0:.3f});']
    over.append('<div class="o" id="dates">del 15 al 31 de diciembre</div>')
    js += [f'  tl.to("#dates", {{ opacity: 1, duration: 0.2, ease: "none" }}, {d0 + 0.3:.3f}); tl.to("#dates", {{ opacity: 0, duration: 0.2, ease: "none" }}, {e0 - 0.22:.3f});']
    over.append('<div class="o" id="logo"><img src="assets/logo-anatolia.png" alt="Anatolia Concept" /></div>')
    over.append(f'<div class="o" id="addr">{st["city"]}<br />{st["addr"][0]}</div>')
    over.append('<div class="o" id="foot">Válido en modelos seleccionados.</div>')
    js += [f'  tl.to("#logo", {{ opacity: 1, duration: 0.6, ease: "sine.out" }}, {e0 + 0.2:.3f});',
           f'  tl.to("#addr", {{ opacity: 1, duration: 0.5, ease: "sine.out" }}, {e0 + 0.8:.3f});',
           f'  tl.to("#foot", {{ opacity: 1, duration: 0.5, ease: "sine.out" }}, {e0 + 1.0:.3f});']
    audio, nvo = mix(sid, total)
    out_dir = ENG / "build" / sid
    out_dir.mkdir(parents=True, exist_ok=True)
    link = out_dir / "assets"
    if not link.exists():
        subprocess.run(["cmd", "/c", "mklink", "/J", str(link), str(ENG / "assets")], capture_output=True)
    shutil.copy(ENG / "hyperframes.json", out_dir / "hyperframes.json")
    page = PAGE
    for k, v in {"@@FONTS@@": FONTS, "@@TOTAL@@": str(total), "@@SHOTS@@": "\n".join(html), "@@OVER@@": "\n".join(over),
                 "@@AUDIO@@": audio, "@@JS@@": "\n".join(js)}.items():
        page = page.replace(k, v)
    (out_dir / "index.html").write_text(page, encoding="utf-8")
    print(f"  {sid}: {total}s · voz: {nvo}/{len(VO)} líneas")
    return out_dir, total


def finish(store, out_dir, total, snap):
    if snap:
        ts = ",".join(f"{x:.2f}" for x in [0.3, 2.0, 5.0, 8.0, 11.5, 15.0, 18.0, 20.5, 24.0, 27.5])
        r = run(["node", engine.HF, "snapshot", "--at", ts, "--no-end", "-o", "snap"], cwd=str(out_dir))
        print((r.stdout + r.stderr)[-200:])
        return
    tmp = ENG / "o" / f"C60_{store}.mp4"
    tmp.parent.mkdir(exist_ok=True)
    r = run(["node", engine.HF, "render", "--quiet", "-o", str(tmp)], cwd=str(out_dir))
    if r.returncode or not tmp.exists():
        raise SystemExit("render falló: " + (r.stdout + r.stderr)[-1200:])
    dest = OUT / store / f"C60__{store}.mp4"
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(str(tmp), str(dest))
    print("listo:", dest, f"({total}s)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--store", default="cbba")
    ap.add_argument("--snap", action="store_true")
    a = ap.parse_args()
    for s in (["cbba", "sc", "lp"] if a.store == "all" else [a.store]):
        print(f"=== C60 · {s} ===", flush=True)
        out_dir, total = build(s)
        finish(s, out_dir, total, a.snap)


if __name__ == "__main__":
    main()
