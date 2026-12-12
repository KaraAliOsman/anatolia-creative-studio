#!/usr/bin/env python3
"""
Campaña "Hasta 60% · 15 al 31 de diciembre" — tres ideas nuevas (9:16, 1080x1920, 30 fps), sin bebé, solo Bolivia.

  E60 "Ningún eco"        Kiasmos – Looped. La sala vacía suena a eco; la alfombra cae y entra la música.
  L60 "La lista del 24"   Hermanos Gutiérrez – El Bueno y El Malo. Pendientes bolivianos del 24 que se tachan.
  Q60 "Aquí"              Hania Rani – Esja. Una sola toma; la sala todavía vacía y lo que pasará el 24.

Música: solo temas reales de artistas reales (sin IA, sin "type beats"); requieren licencia de sincronización para pauta.
Voz: grabaciones reales de ElevenLabs en campaign/vo (C_01, C_04, C_05, C_06) reutilizadas.
Física: velocidad nativa siempre (sin setpts). Uso: py -3.14 scripts/campana_dic60_ideas.py [E60|L60|Q60|all] --store cbba [--snap]
Salida: renders/campana_60/<tienda>/<pieza>__<tienda>.mp4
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
RAW, OUT, VO, SFX = PROJ / "raw", PROJ / "renders" / "campana_60", PROJ / "campaign" / "vo", PROJ / "brand_references" / "sfx"
MP = PROJ / "music_library_pro"


def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def dur_of(f):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)]).stdout)


def prep(key, a, b, look):
    src = RAW / (key + ".mp4")
    w, h, fps, d = engine.probe(src)
    b = min(b, d - 0.02)
    name = hashlib.md5(f"{key}|{a:.3f}|{b:.3f}|{look}|ideas1".encode()).hexdigest()[:12] + ".mp4"
    out = ENG / "assets" / "clips" / name
    if not out.exists():
        sharpen = ",unsharp=5:5:0.35" if w < 1000 else ""
        vf = (f"scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920{sharpen},fps=30,{look},format=yuv420p")
        tmp = out.with_name(out.stem + ".tmp.mp4")
        r = run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{a}", "-t", f"{b - a:.3f}", "-i", str(src), "-an", "-vf", vf,
                 "-c:v", "libx264", "-crf", "16", "-preset", "medium", str(tmp)])
        if r.returncode:
            raise SystemExit(f"ffmpeg {key}: {r.stderr[-300:]}")
        os.replace(tmp, out)
    L = dur_of(out)
    sc = run(["ffmpeg", "-nostdin", "-i", str(out), "-vf", "select='gt(scene,0.3)',showinfo", "-f", "null", "-"]).stderr
    if [c for c in (float(l.split("pts_time:")[1].split()[0]) for l in sc.splitlines() if "pts_time:" in l) if 0.1 < c < L - 0.1]:
        print(f"  AVISO corte interno: {key} {a}-{b}")
    return name, L


# ------------------------------------------------------------------ audio
def mix(sid, total, music, m_start, m_gain=-3.0, mute_until=0.0, fade_in=0.4, vo=(), sfx=(), pre=0.0):
    """vo: [(archivo, seg, echo:bool)]; sfx: [(archivo, seg, gain_db)]. Música baja 9 dB bajo la voz (rampa 0,2 s)."""
    ins = ["-ss", f"{m_start:.3f}", "-t", f"{total + 0.3:.3f}", "-i", str(music)]
    fc = [f"[0:a]aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-17:TP=-2:LRA=9,volume={m_gain}dB[m0]"]
    gate = f"volume='if(lt(t\\,{mute_until:.3f})\\,{pre}\\,1)':eval=frame," if mute_until else ""
    spans, labels = [], []
    k = 1
    for f, at, echo in vo:
        ins += ["-i", str(f)]
        d = dur_of(f)
        fx = "aecho=0.8:0.75:140|310|520|780:0.55|0.42|0.30|0.20," if echo else ""
        ms = int(at * 1000)
        fc.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,{fx}adelay={ms}|{ms},apad[v{k}]")
        labels.append(f"[v{k}]")
        if not echo:
            spans.append((at - 0.15, at + d + 0.25))
        k += 1
    for f, at, g in sfx:
        ins += ["-i", str(f)]
        ms = int(at * 1000)
        fc.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,volume={g}dB,adelay={ms}|{ms},apad[v{k}]")
        labels.append(f"[v{k}]")
        k += 1
    C = "\\,"
    if spans:
        ramps = [f"clip(min((t-{a - 0.2:.2f})/0.2{C}({b + 0.2:.2f}-t)/0.2){C}0{C}1)" for a, b in spans]
        duck = ramps[0]
        for r in ramps[1:]:
            duck = f"max({duck}{C}{r})"
        duckf = f"volume='1-0.645*{duck}':eval=frame,"
    else:
        duckf = ""
    fc.append(f"[m0]{gate}{duckf}afade=t=in:st={0 if pre else mute_until:.3f}:d={fade_in},afade=t=out:st={total - 2.2:.3f}:d=2.2[m]")
    if labels:
        fc.append("[m]" + "".join(labels) + f"amix=inputs={len(labels) + 1}:normalize=0[mx]")
        last = "[mx]"
    else:
        last = "[m]"
    fc.append(f"{last}atrim=0:{total:.3f},loudnorm=I=-14:TP=-1.5:LRA=11[out]")
    out = ENG / "assets" / "audio" / f"{sid}.m4a"
    r = run(["ffmpeg", "-nostdin", "-v", "error", "-y", *ins, "-filter_complex", ";".join(fc), "-map", "[out]",
             "-ac", "2", "-ar", "48000", "-c:a", "aac", "-b:a", "256k", str(out)])
    if r.returncode:
        raise SystemExit("audio: " + r.stderr[-700:])
    return out.name


# ------------------------------------------------------------------ página
FONTS = """
  @font-face { font-family: "Inst"; src: url("assets/fonts/InstrumentSans-Medium.ttf"); font-weight: 500; }
  @font-face { font-family: "Inst"; src: url("assets/fonts/InstrumentSans-SemiBold.ttf"); font-weight: 600; }
  @font-face { font-family: "InterT"; src: url("assets/fonts/inter-tight.woff2") format("woff2"); font-weight: 100 900; }
  @font-face { font-family: "Jost"; src: url("assets/fonts/Jost-Medium.ttf"); font-weight: 500; }
  @font-face { font-family: "Jost"; src: url("assets/fonts/Jost-SemiBold.ttf"); font-weight: 600; }
"""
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
.o { position: absolute; z-index: 60; opacity: 0; color: #fff; }
.sh { text-shadow: 0 1px 3px rgba(0,0,0,.35), 0 2px 26px rgba(0,0,0,.5); }
#endbg { position: absolute; inset: 0; z-index: 55; opacity: 0; }
#logo { left: 50%; top: 690px; width: 560px; margin-left: -280px; }
#logo img { display: block; width: 560px; height: auto; }
#addr { left: 0; right: 0; top: 1150px; text-align: center; font: 500 34px Inst; color: rgba(255,255,255,.82); line-height: 1.45; }
#foot { left: 0; right: 0; top: 1560px; text-align: center; font: 500 28px Inst; color: rgba(255,255,255,.55); }
@@CSS@@
</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="@@TOTAL@@" data-width="1080" data-height="1920" data-fps="30">
@@SHOTS@@
<div id="endbg" style="background:@@ENDBG@@"></div>
@@OVER@@
<div class="o" id="logo"><img src="assets/logo-anatolia.png" alt="Anatolia Concept" /></div>
<div class="o" id="addr">@@CITY@@<br />@@ADDR@@</div>
<div class="o" id="foot">Válido en modelos seleccionados.</div>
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


def show(sel, a, b, fade=0.18, y=0):
    yy = f", y: {y}" if y else ""
    return (f'  tl.fromTo("{sel}", {{ opacity: 0{yy} }}, {{ opacity: 1, y: 0, duration: {fade}, ease: "power1.out" }}, {a:.3f});\n'
            f'  tl.to("{sel}", {{ opacity: 0, duration: {fade}, ease: "none" }}, {b - fade:.3f});')


def assemble(sid, st, shots, look, css, over, js, audio_fn, end_at, end_bg="#000"):
    html, t = [], 0.0
    for z, s in enumerate(shots, start=1):
        if s.get("key"):
            name, L = prep(s["key"], s["a"], s["b"], look)
            d = round(min(L - 0.04, s["d"] + s.get("tail", 0.0)), 3)
            if L + 0.06 < s["d"]:
                print(f"  AVISO plano {z} corto: {L:.2f}s < {s['d']}s")
            html.append(f'<div class="cam" style="z-index:{z}"><video id="s{z:02d}" src="assets/clips/{name}" data-start="{t:.3f}" '
                        f'data-duration="{d}" data-media-start="0" data-track-index="1" muted playsinline></video></div>')
        t += s["d"]
    total = round(t, 3)
    js = list(js) + [f'  tl.to("#endbg", {{ opacity: 1, duration: 0.35, ease: "none" }}, {end_at - 0.05:.3f});',
                     f'  tl.to("#logo", {{ opacity: 1, duration: 0.6, ease: "sine.out" }}, {end_at + 0.2:.3f});',
                     f'  tl.to("#addr", {{ opacity: 1, duration: 0.5, ease: "sine.out" }}, {end_at + 0.7:.3f});',
                     f'  tl.to("#foot", {{ opacity: 1, duration: 0.5, ease: "sine.out" }}, {end_at + 0.9:.3f});']
    audio = audio_fn(total)
    out_dir = ENG / "build" / sid
    out_dir.mkdir(parents=True, exist_ok=True)
    if not (out_dir / "assets").exists():
        subprocess.run(["cmd", "/c", "mklink", "/J", str(out_dir / "assets"), str(ENG / "assets")], capture_output=True)
    shutil.copy(ENG / "hyperframes.json", out_dir / "hyperframes.json")
    page = PAGE
    for k, v in {"@@FONTS@@": FONTS, "@@CSS@@": css, "@@TOTAL@@": str(total), "@@SHOTS@@": "\n".join(html), "@@OVER@@": "\n".join(over),
                 "@@AUDIO@@": audio, "@@JS@@": "\n".join(js), "@@ENDBG@@": end_bg, "@@CITY@@": st["city"], "@@ADDR@@": st["addr"][0]}.items():
        page = page.replace(k, v)
    (out_dir / "index.html").write_text(page, encoding="utf-8")
    print(f"  {sid}: {total}s")
    return out_dir, total


def vo(name):
    for ext in (".wav", ".mp3", ".m4a"):
        p = VO / (name + ext)
        if p.exists():
            return p
    raise SystemExit(f"falta la voz {name}")


WARM = "eq=contrast=1.03:saturation=0.92:gamma=0.98,colorbalance=rs=0.02:gs=0.006:bs=-0.025,curves=all='0/0.03 1/0.97'"
NEUTRAL = "eq=contrast=1.04:saturation=0.95,curves=all='0/0.025 1/0.975'"


# ================================================================== E60 · Ningún eco
def build_E(store):
    st = engine.STORES[store]
    LAND = 6.05  # la alfombra "cae": entra el golpe de Kiasmos
    shots = [
        {"key": "fb_anatoliaconcept_lp/1053169369672448", "a": 19.3, "b": 21.08, "d": 1.75},  # cuadro 0: pasillo de mármol desnudo
        {"key": "fb_anatoliabolivia/1332169862148719", "a": 5.0, "b": 7.45, "d": 2.45},  # se desenrolla
        {"key": "fb_anatoliabolivia/1332169862148719", "a": 7.55, "b": 9.4, "d": 1.85},
        {"key": "ig_casalfombras/DURgdzDjtST", "a": 18.4, "b": 20.25, "d": 1.8},     # la misma sala, con alfombra
        {"key": "fb_anatoliabolivia/927652095509916", "a": 0.5, "b": 4.3, "d": 3.75},
        {"key": "fb_AnatoliaconceptSC/1783166466350578", "a": 5.0, "b": 8.95, "d": 3.9},  # oferta sobre la sala
        {"key": "fb_anatoliabolivia/927652095509916", "a": 12.0, "b": 14.95, "d": 2.9},  # fechas
        {"key": None, "d": 3.5},                                                     # cierre
    ]
    css = """
.e1 { left: 90px; right: 90px; text-align: center; font: 500 54px Inst; letter-spacing: -0.01em; line-height: 1.2; }
#t1 { top: 900px; }
#t2 { top: 1290px; }
#off { left: 0; right: 0; top: 820px; text-align: center; }
#off .a { font: 600 128px Inst; letter-spacing: -0.02em; line-height: 1; }
#off .b { font: 500 40px Inst; margin-top: 30px; letter-spacing: 0; color: rgba(255,255,255,.85); }
#t3 { top: 1300px; }
#t1 { top: 1260px; color: #1b1814; text-shadow: none; font-weight: 600; }
#vel { left: 0; top: 0; width: 1080px; height: 1920px; background: #000; z-index: 58; }
"""
    over = ['<div class="o" id="vel"></div>',
            '<div class="o e1" id="t1" style="opacity:1">una casa sin alfombras<br />suena así.</div>',
            '<div class="o e1 sh" id="t2">que se escuche la familia,<br />no el piso.</div>',
            '<div class="o" id="off"><div class="a">hasta 60%</div><div class="b">en alfombras turcas y persas</div></div>',
            '<div class="o e1 sh" id="t3">del 15 al 31 de diciembre</div>']
    O, D = 11.6, 15.5  # inicio de la oferta y de las fechas
    js = ['  tl.to("#t1", { opacity: 0, duration: 0.15, ease: "none" }, 1.6);',
          show("#t2", 8.1, 11.55), show("#off", O + 0.2, D - 0.05, 0.25), show("#t3", D + 0.25, 18.35),
          f'  tl.fromTo("#vel", {{ opacity: 0 }}, {{ opacity: 0.42, duration: 0.3, ease: "none" }}, {O:.3f});',
          f'  tl.to("#vel", {{ opacity: 0, duration: 0.3, ease: "none" }}, {D - 0.1:.3f});']
    music = MP / "07_minimal_analog_architecture" / "18_7tqCc6H51jw_Kiasmos_-_Looped.mp3"
    audio = lambda total: mix(f"E60_{store}", total, music, 15.9 - LAND, m_gain=-1.0, mute_until=LAND - 0.04, fade_in=1.5, pre=0.22,
                              vo=[(vo("C_01"), 0.3, True), (vo("C_04"), O + 0.2, False), (vo("C_05"), D + 0.2, False), (vo("C_06"), 18.7, False)],
                              sfx=[(SFX / "fabric_unroll_swell.wav", 1.75, -10), (SFX / "sub_drop_obsidian.wav", LAND - 0.02, -8)])
    return assemble(f"E60_{store}", st, shots, NEUTRAL, css, over, js, audio, end_at=18.4)


# ================================================================== L60 · La lista del 24
def build_L(store):
    st = engine.STORES[store]
    shots = [
        {"key": "fb_anatoliabolivia/758268968970473", "a": 3.3, "b": 6.55, "d": 3.2},
        {"key": "fb_anatoliabolivia/5607235719393192", "a": 0.3, "b": 3.55, "d": 3.2},
        {"key": "fb_anatoliabolivia/927652095509916", "a": 8.0, "b": 11.25, "d": 3.2},
        {"key": "fb_anatoliaconcept_lp/966467946522224", "a": 6.5, "b": 9.55, "d": 3.0},   # alfombras sobre el piso: falta elegir
        {"key": "fb_anatoliabolivia/5607235719393192", "a": 6.0, "b": 9.4, "d": 3.4},      # la sala lista
        {"key": "fb_AnatoliaconceptSC/1783166466350578", "a": 5.0, "b": 8.05, "d": 3.0},
        {"key": None, "d": 3.6},
    ]
    css = """
#list { left: 80px; top: 300px; width: 920px; font-family: InterT; color: #fff; }
#list .k { font: 600 28px InterT; letter-spacing: .14em; text-transform: uppercase; opacity: .9; margin-bottom: 30px; }
#list .i { display: table; position: relative; font-weight: 600; font-size: 70px; letter-spacing: -0.035em; line-height: 1.18; opacity: 0; white-space: nowrap; }
#list .i s { position: absolute; left: -4px; top: 53%; height: 6px; width: 0; background: #fff; border-radius: 3px; }
#off { left: 80px; top: 300px; font-family: InterT; color: #fff; }
#off .a { font-weight: 700; font-size: 168px; letter-spacing: -0.05em; line-height: .95; }
#off .b { font-weight: 600; font-size: 52px; letter-spacing: -0.03em; margin-top: 18px; }
#dt { left: 80px; top: 300px; font: 700 96px InterT; letter-spacing: -0.045em; line-height: 1.0; color: #fff; }
"""
    items = ["picana para el 24", "chocolate con buñuelos", "sillas prestadas del vecino", "la alfombra de la sala."]
    rows = "".join(f'<div class="i" id="i{n}">{txt}<s id="s{n}" style="width:0"></s></div>' for n, txt in enumerate(items))
    over = [f'<div class="o sh" id="list" style="opacity:1"><div class="k" id="lk" style="opacity:0">pendientes del 24</div>{rows}</div>',
            '<div class="o sh" id="off"><div class="a">hasta 60%</div><div class="b">en alfombras turcas y persas</div></div>',
            '<div class="o sh" id="dt">del 15 al 31<br />de diciembre.</div>']
    js = ['  tl.set("#lk", { opacity: 1 }, 0); tl.set("#i0", { opacity: 1 }, 0);']
    for n, (at, tick) in enumerate([(0.0, 1.7), (3.2, 4.9), (6.4, 8.1), (9.6, None)]):
        if n:
            js.append(f'  tl.fromTo("#i{n}", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.22, ease: "power2.out" }}, {at:.3f});')
        if tick:
            js.append(f'  tl.to("#s{n}", {{ width: "102%", duration: 0.32, ease: "power2.inOut" }}, {tick:.3f});')
            js.append(f'  tl.to("#i{n}", {{ opacity: 0.55, duration: 0.3 }}, {tick + 0.3:.3f});')
    js += ['  tl.to("#list", { opacity: 0, duration: 0.2, ease: "none" }, 12.45);',
           show("#off", 12.75, 16.35, 0.22, 18), show("#dt", 16.6, 19.35, 0.22, 18)]
    music = MP / "03_khruangbin_analog_groove" / "05_tMjMzklFO_I_Hermanos_Gutirrez_-_El_Bueno_Y_El_Malo_Official_Musi.mp3"
    ticks = [(SFX / "text_pop_clean.wav", t, -16) for t in (1.7, 4.9, 8.1)]
    audio = lambda total: mix(f"L60_{store}", total, music, 40.0, m_gain=-1.0, fade_in=0.25,
                              vo=[(vo("C_04"), 12.8, False), (vo("C_05"), 16.7, False), (vo("C_06"), 19.8, False)], sfx=ticks)
    return assemble(f"L60_{store}", st, shots, WARM, css, over, js, audio, end_at=19.4, end_bg=st["color"])


# ================================================================== Q60 · Aquí
def build_Q(store):
    st = engine.STORES[store]
    shots = [{"key": "fb_anatoliabolivia/569306829336455", "a": 0.5, "b": 25.05, "d": 24.5},  # una sola toma, sin cortes
             {"key": None, "d": 3.5}]
    css = """
.q { font-family: Jost; font-weight: 500; font-size: 58px; letter-spacing: -0.005em; line-height: 1.1; white-space: nowrap; }
.q b { font-weight: 600; }
#q1 { left: 440px; top: 300px; transform: rotate(-4deg); }
#q2 { left: 110px; top: 590px; transform: rotate(3deg); }
#q3 { left: 450px; top: 540px; transform: rotate(-2.5deg); font-size: 54px; }
#q4 { left: 120px; top: 1180px; transform: rotate(-3.5deg); font-size: 110px; }
#q5 { left: 130px; top: 1330px; transform: rotate(-3.5deg); font-size: 52px; }
"""
    over = ['<div class="o q sh" id="q1">aquí, el árbol.</div>',
            '<div class="o q sh" id="q2">aquí, los abuelos.</div>',
            '<div class="o q sh" id="q3">aquí, la siesta<br />después de la cena.</div>',
            '<div class="o q sh" id="q4">aquí, hasta 60%.</div>',
            '<div class="o q sh" id="q5">del 15 al 31 de diciembre</div>']
    js = [show("#q1", 0.4, 3.9, 0.3), show("#q2", 4.6, 8.3, 0.3), show("#q3", 9.0, 13.4, 0.3),
          show("#q4", 17.4, 24.3, 0.35), show("#q5", 21.5, 24.3, 0.35)]
    # la cámara orbita hacia la derecha: las notas derivan con el espacio
    js += ['  tl.to("#q1", { x: 85, duration: 3.5, ease: "none" }, 0.4);', '  tl.to("#q2", { x: 15, duration: 3.7, ease: "none" }, 4.6);',
           '  tl.to("#q3", { x: 45, y: 75, duration: 4.4, ease: "none" }, 9.0);', '  tl.to("#q4, #q5", { x: 40, duration: 6.9, ease: "none" }, 17.4);']
    music = MP / "04_european_felt_piano_strings" / "05_EmOcsAIIx1Q_hania_rani_-_esja.mp3"
    audio = lambda total: mix(f"Q60_{store}", total, music, 24.0, m_gain=0.0, fade_in=1.2,
                              vo=[(vo("C_01"), 13.9, False), (vo("C_04"), 17.6, False), (vo("C_05"), 21.6, False), (vo("C_06"), 24.8, False)])
    return assemble(f"Q60_{store}", st, shots, WARM, css, over, js, audio, end_at=24.5)


BUILD = {"E60": build_E, "L60": build_L, "Q60": build_Q}


def finish(sid, store, out_dir, total, snap, piece):
    if snap:
        ts = ",".join(f"{x:.2f}" for x in [i * total / 12 + 0.3 for i in range(12)])
        r = run(["node", engine.HF, "snapshot", "--at", ts, "--no-end", "-o", "snap"], cwd=str(out_dir))
        print((r.stdout + r.stderr)[-150:])
        return
    tmp = ENG / "o" / f"{sid}.mp4"
    tmp.parent.mkdir(exist_ok=True)
    r = run(["node", engine.HF, "render", "--quiet", "-o", str(tmp)], cwd=str(out_dir))
    if r.returncode or not tmp.exists():
        raise SystemExit("render falló: " + (r.stdout + r.stderr)[-1200:])
    dest = OUT / store / f"{piece}__{store}.mp4"
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(str(tmp), str(dest))
    print("listo:", dest, f"({total}s)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("piece", choices=list(BUILD) + ["all"])
    ap.add_argument("--store", default="cbba")
    ap.add_argument("--snap", action="store_true")
    a = ap.parse_args()
    for pc in (list(BUILD) if a.piece == "all" else [a.piece]):
        for s in (["cbba", "sc", "lp"] if a.store == "all" else [a.store]):
            print(f"=== {pc} · {s} ===", flush=True)
            out_dir, total = BUILD[pc](s)
            finish(f"{pc}_{s}", s, out_dir, total, a.snap, pc)


if __name__ == "__main__":
    main()
