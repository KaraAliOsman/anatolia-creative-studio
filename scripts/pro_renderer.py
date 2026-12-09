#!/usr/bin/env python3
"""
Pro-Grade Automated 9:16 Video Renderer for Anatolia Video Factory.
Combines:
  - Strict people-policy verification against analysis/catalog.json
  - Real benchmark FFmpeg color grading (presets/color_grades.json)
  - Real transitions (cut, dissolve, fadeblack, smoothleft, wipeleft)
  - Pixel-perfect typography & offer overlays rendered with our 32 local .ttf fonts
    (supports: jaipur_sale, ruggable_stack, zara_story, nordic_gold, cctapis_craft, none)
  - Real layered SFX audio (sub-drop on opener, whoosh on transitions, gold chime on outro)
"""

import argparse
import json
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE_DIR = Path(r"c:\Users\alios\Downloads\anatolia_video_factory")
CATALOG_PATH = BASE_DIR / "analysis" / "catalog.json"
REF_DIR = BASE_DIR / "brand_references"
FONTS_DIR = REF_DIR / "fonts"
SFX_DIR = REF_DIR / "sfx"
PRESETS_PATH = REF_DIR / "presets" / "color_grades.json"
RENDERS_DIR = BASE_DIR / "renders"

W, H = 1080, 1920


def draw_tracked_text(draw: ImageDraw.ImageDraw, text: str, cx: int, y: int, font: ImageFont.FreeTypeFont, fill, tracking_px: int = 0):
    if tracking_px <= 0:
        bbox = draw.textbbox((0, 0), text, font=font)
        tw = bbox[2] - bbox[0]
        draw.text((cx - tw // 2, y), text, font=font, fill=fill)
        return
    widths = [draw.textbbox((0, 0), ch, font=font)[2] for ch in text]
    total_w = sum(widths) + tracking_px * max(0, len(text) - 1)
    x = cx - total_w // 2
    for ch, cw in zip(text, widths):
        draw.text((x, y), ch, font=font, fill=fill)
        x += cw + tracking_px


def make_gradient_plate(dark_alpha: int = 135) -> Image.Image:
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    # Soft radial-ish vertical protection around center band + top/bottom subtle vignette
    for y in range(H):
        # Smooth centered band (y=620..1320) + subtle top/bottom edges
        dist_center = abs(y - 960) / 480.0
        a_center = max(0.0, 1.0 - dist_center ** 1.6) * dark_alpha
        a_edge = max(0.0, (abs(y - 960) - 620) / 340.0) * (dark_alpha * 0.65)
        alpha = int(min(220, max(a_center, a_edge)))
        if alpha > 0:
            draw.line([(0, y), (W, y)], fill=(10, 9, 8, alpha))
    return img


def render_overlay_png(style: str, out_png: Path, eyebrow: str = "", headline: str = "", subline: str = "", badge: str = ""):
    img = make_gradient_plate(145 if style != "none" else 0)
    draw = ImageDraw.Draw(img)
    cx = W // 2

    def fnt(name: str, sz: int):
        return ImageFont.truetype(str(FONTS_DIR / name), sz)

    if style == "jaipur_sale":
        ey = eyebrow or "ANATOLIA CONCEPT"
        hd = headline or "SALE"
        sb = subline or "500+ ALFOMBRAS TURCAS  |  HASTA 50% OFF"
        draw_tracked_text(draw, ey.upper(), cx, 780, fnt("Jost-Light.ttf", 30), (255, 255, 255, 235), tracking_px=10)
        draw_tracked_text(draw, hd.upper(), cx, 835, fnt("Jost-Bold.ttf", 148), (255, 255, 255, 255), tracking_px=12)
        draw_tracked_text(draw, sb.upper(), cx, 1020, fnt("Manrope-Bold.ttf", 28), (246, 244, 239, 245), tracking_px=5)

    elif style == "ruggable_stack":
        ey = eyebrow or "Presentando"
        hd = headline or "SEDA TURCA"
        sb = subline or "FÁCIL LIMPIEZA · HIPOALERGÉNICA"
        bg_txt = badge or "2+ ALFOMBRAS · 15% OFF"
        draw_tracked_text(draw, ey, cx, 760, fnt("PlayfairDisplay-RegularItalic.ttf", 54), (246, 244, 239, 240), tracking_px=1)
        draw_tracked_text(draw, sb.upper(), cx, 845, fnt("Manrope-ExtraBold.ttf", 26), (235, 232, 221, 245), tracking_px=6)
        draw_tracked_text(draw, hd.upper(), cx, 895, fnt("PlayfairDisplay-Bold.ttf", 104), (255, 255, 255, 255), tracking_px=2)
        # Clean terracotta rectangular offer badge (0px sharp luxury or subtle 2px)
        bf = fnt("Manrope-Bold.ttf", 28)
        bw = draw.textbbox((0, 0), bg_txt.upper(), font=bf)[2] + 90
        bx0, by0 = cx - bw // 2, 1055
        draw.rectangle([bx0, by0, bx0 + bw, by0 + 68], fill=(147, 75, 50, 245))
        draw_tracked_text(draw, bg_txt.upper(), cx, by0 + 16, bf, (255, 255, 255, 255), tracking_px=4)

    elif style == "zara_story":
        ey = eyebrow or "[ Historia 01 ]"
        hd = headline or "Navidad en Casa"
        sb = subline or "( Santa Cruz · Cochabamba · La Paz )"
        draw_tracked_text(draw, ey, cx, 800, fnt("SpaceMono-Regular.ttf", 28), (236, 234, 226, 230), tracking_px=4)
        draw_tracked_text(draw, hd, cx, 865, fnt("CormorantGaramond-SemiBold.ttf", 106), (255, 255, 255, 255), tracking_px=2)
        draw_tracked_text(draw, sb, cx, 1005, fnt("CormorantGaramond-RegularItalic.ttf", 44), (236, 234, 226, 235), tracking_px=2)

    elif style == "nordic_gold":
        ey = eyebrow or "ANATOLIA CONCEPT"
        hd = headline or "ESENCIA"
        sb = subline or "COLECCIÓN MÁRMOL & ORO"
        draw_tracked_text(draw, ey.upper(), cx, 290, fnt("Jost-Regular.ttf", 24), (252, 250, 238, 220), tracking_px=11)
        draw_tracked_text(draw, hd.upper(), cx, 845, fnt("CormorantGaramond-SemiBoldItalic.ttf", 146), (212, 175, 104, 255), tracking_px=8)
        draw_tracked_text(draw, sb.upper(), cx, 1030, fnt("Jost-Light.ttf", 26), (252, 250, 238, 225), tracking_px=8)

    elif style == "cctapis_craft":
        ey = eyebrow or "CAPÍTULO 01 · ARTE TEXTIL"
        hd = headline or "SIN MIEDO AL COLOR"
        sb = subline or "“Piezas únicas tejidas para transformar el espacio.”"
        # Clean matte gallery crimson card in upper-middle
        draw.rectangle([120, 770, W - 120, 995], fill=(142, 0, 0, 232))
        draw_tracked_text(draw, ey.upper(), cx, 808, fnt("SpaceMono-Bold.ttf", 24), (253, 238, 227, 240), tracking_px=5)
        draw_tracked_text(draw, hd.upper(), cx, 868, fnt("Jost-SemiBold.ttf", 64), (255, 255, 255, 255), tracking_px=4)
        # Yellow cinema subtitle at bottom safe zone
        draw_tracked_text(draw, sb, cx, 1410, fnt("Inter-SemiBold.ttf", 32), (242, 202, 86, 255), tracking_px=0)

    img.save(out_png, "PNG")


def render_outro_png(out_png: Path, city_line: str = "COCHABAMBA  ·  SANTA CRUZ  ·  LA PAZ"):
    img = make_gradient_plate(185)
    draw = ImageDraw.Draw(img)
    cx = W // 2
    f_brand = ImageFont.truetype(str(FONTS_DIR / "CormorantGaramond-SemiBold.ttf"), 84)
    f_sub = ImageFont.truetype(str(FONTS_DIR / "Jost-Light.ttf"), 24)
    f_cta = ImageFont.truetype(str(FONTS_DIR / "Manrope-SemiBold.ttf"), 26)
    draw_tracked_text(draw, "ANATOLIA CONCEPT", cx, 825, f_brand, (212, 175, 104, 255), tracking_px=6)
    draw_tracked_text(draw, city_line.upper(), cx, 940, f_sub, (252, 250, 238, 235), tracking_px=6)
    draw.line([(cx - 120, 1005), (cx + 120, 1005)], fill=(212, 175, 104, 180), width=2)
    draw_tracked_text(draw, "ESCRÍBENOS PARA ASESORÍA PERSONALIZADA", cx, 1035, f_cta, (255, 255, 255, 240), tracking_px=3)
    img.save(out_png, "PNG")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--recipe", required=True, type=Path)
    ap.add_argument("--grade", default="zara_golden_editorial", help="Color grade preset key from presets/color_grades.json")
    ap.add_argument("--transition", default="dissolve", choices=["cut", "dissolve", "fadeblack", "smoothleft", "wipeleft"])
    ap.add_argument("--trans-dur", type=float, default=0.35)
    ap.add_argument("--overlay", default="nordic_gold", choices=["none", "jaipur_sale", "ruggable_stack", "zara_story", "nordic_gold", "cctapis_craft"])
    ap.add_argument("--eyebrow", default="")
    ap.add_argument("--headline", default="")
    ap.add_argument("--subline", default="")
    ap.add_argument("--badge", default="")
    ap.add_argument("--out-name", default="")
    ap.add_argument("--no-sfx", action="store_true")
    args = ap.parse_args()

    catalog = {it["key"]: it for it in json.loads(CATALOG_PATH.read_text(encoding="utf-8"))}
    presets = json.loads(PRESETS_PATH.read_text(encoding="utf-8"))["color_grades"]
    grade_vf = presets.get(args.grade, {}).get("ffmpeg_vf", "null")

    recipe = json.loads(args.recipe.read_text(encoding="utf-8"))
    clips = recipe["clips"]
    out_stem = args.out_name or f"{recipe['output_name']}_PRO_{args.overlay}"
    RENDERS_DIR.mkdir(parents=True, exist_ok=True)
    tmp = RENDERS_DIR / f".tmp_{out_stem}"
    tmp.mkdir(exist_ok=True)

    # 1) Cut, normalize 1080x1920 30fps, and apply benchmark color grade to each clip
    parts = []
    durs = []
    for i, c in enumerate(clips):
        meta = catalog[c["key"]]
        if not meta.get("people_allowed", False) and c.get("has_people", False):
            raise ValueError(f"POLICY BLOCK: Cannot use people clip from {c['key']}")
        s, e = float(c["start"]), float(c["end"])
        d = max(1.0, e - s)
        part = tmp / f"p{i:02d}.mp4"
        vf = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps=30,setsar=1,{grade_vf}"
        subprocess.run([
            "ffmpeg", "-y", "-loglevel", "error",
            "-ss", f"{s:.2f}", "-t", f"{d:.2f}",
            "-i", meta["video_path"],
            "-vf", vf,
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-an",
            str(part),
        ], check=True)
        parts.append(part)
        durs.append(d)

    # 2) Assemble with xfade transitions or hard cuts
    joined_video = tmp / "joined.mp4"
    trans_times = []
    if args.transition == "cut" or len(parts) == 1:
        concat_txt = tmp / "concat.txt"
        concat_txt.write_text("\n".join(f"file '{p.as_posix()}'" for p in parts), encoding="utf-8")
        subprocess.run([
            "ffmpeg", "-y", "-loglevel", "error",
            "-f", "concat", "-safe", "0", "-i", str(concat_txt),
            "-c", "copy", str(joined_video),
        ], check=True)
        acc = 0.0
        for d in durs[:-1]:
            acc += d
            trans_times.append(acc)
        total_dur = sum(durs)
    else:
        inputs = []
        for p in parts:
            inputs.extend(["-i", str(p)])
        td = args.trans_dur
        f_lines = []
        cur_label = "[0:v]"
        offset = durs[0] - td
        for i in range(1, len(parts)):
            nxt = f"[{i}:v]"
            out_lbl = f"[v{i}]" if i < len(parts) - 1 else "[vout]"
            f_lines.append(f"{cur_label}{nxt}xfade=transition={args.transition}:duration={td:.2f}:offset={offset:.2f}{out_lbl}")
            trans_times.append(offset)
            cur_label = out_lbl
            offset += durs[i] - td
        total_dur = offset + td
        subprocess.run([
            "ffmpeg", "-y", "-loglevel", "error",
            *inputs,
            "-filter_complex", ";".join(f_lines),
            "-map", "[vout]",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p",
            str(joined_video),
        ], check=True)

    # 3) Composite Opening Title/Offer PNG (0.2s -> 3.4s) + Outro Brand Lockup (last 2.6s)
    graded_video = tmp / "with_titles.mp4"
    if args.overlay != "none":
        open_png = tmp / "open.png"
        outro_png = tmp / "outro.png"
        render_overlay_png(args.overlay, open_png, args.eyebrow, args.headline, args.subline, args.badge)
        render_outro_png(outro_png)
        outro_start = max(3.8, total_dur - 2.6)
        fc = (
            f"[1:v]format=rgba,fade=t=in:st=0.15:d=0.45:alpha=1,fade=t=out:st=3.0:d=0.45:alpha=1[op];"
            f"[2:v]format=rgba,fade=t=in:st={outro_start:.2f}:d=0.45:alpha=1[ed];"
            f"[0:v][op]overlay=0:0:enable='between(t,0.15,3.50)'[v1];"
            f"[v1][ed]overlay=0:0:enable='gte(t,{outro_start:.2f})'[vout]"
        )
        subprocess.run([
            "ffmpeg", "-y", "-loglevel", "error",
            "-i", str(joined_video),
            "-loop", "1", "-t", f"{total_dur:.2f}", "-i", str(open_png),
            "-loop", "1", "-t", f"{total_dur:.2f}", "-i", str(outro_png),
            "-filter_complex", fc,
            "-map", "[vout]",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p",
            str(graded_video),
        ], check=True)
    else:
        graded_video = joined_video

    # 4) Layer studio SFX (opener sub-drop + soft whooshes on transitions + gold shimmer on outro)
    final_mp4 = RENDERS_DIR / f"{out_stem}.mp4"
    if args.no_sfx:
        final_mp4.write_bytes(graded_video.read_bytes())
    else:
        sfx_inputs = ["-i", str(graded_video)]
        # Silent base track matching video duration
        sfx_inputs.extend(["-f", "lavfi", "-t", f"{total_dur:.2f}", "-i", "anullsrc=r=48000:cl=stereo"])
        afilters = []
        mix_labels = ["[1:a]"]
        in_idx = 2

        def add_sfx(wav_name: str, delay_sec: float, vol: float):
            nonlocal in_idx
            wp = SFX_DIR / wav_name
            if not wp.exists():
                return
            sfx_inputs.extend(["-i", str(wp)])
            ms = max(0, int(delay_sec * 1000))
            lbl = f"[a{in_idx}]"
            afilters.append(f"[{in_idx}:a]adelay={ms}|{ms},volume={vol:.2f}{lbl}")
            mix_labels.append(lbl)
            in_idx += 1

        # Opener sub-drop
        add_sfx("sub_drop_obsidian.wav", 0.15, 0.75)
        # Transition whooshes
        whoosh_file = "whoosh_fast_whip.wav" if args.transition == "cut" else "whoosh_soft_luxury.wav"
        for tt in trans_times:
            add_sfx(whoosh_file, max(0.0, tt - 0.18), 0.45)
        # Outro shimmer
        add_sfx("shimmer_gold_chime.wav", max(3.5, total_dur - 2.6), 0.55)

        afilters.append(f"{''.join(mix_labels)}amix=inputs={len(mix_labels)}:duration=first:dropout_transition=0,alimiter=limit=0.95[aout]")
        subprocess.run([
            "ffmpeg", "-y", "-loglevel", "error",
            *sfx_inputs,
            "-filter_complex", ";".join(afilters),
            "-map", "0:v", "-map", "[aout]",
            "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
            "-shortest",
            str(final_mp4),
        ], check=True)

    print(f"=== PRO RENDER COMPLETE ({total_dur:.1f}s | grade={args.grade} | overlay={args.overlay} | trans={args.transition}) ===")
    print(f"  FILE: {final_mp4} ({final_mp4.stat().st_size / 1e6:.2f} MB)")


if __name__ == "__main__":
    main()
