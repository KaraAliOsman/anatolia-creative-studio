#!/usr/bin/env python3
"""
Automated FFmpeg Clip Cutter & Remix Assembler for Anatolia Video Factory.
- Enforces strict people policy: blocks segments containing people when sourced
  from NO_PEOPLE accounts (casalfombras, alfombras.turcas, mundo_de_alfombras).
- Can either:
  1) Export clean individual B-roll subclips from catalog.json (`--export-broll`)
  2) Render a full 9:16 remix video from a JSON recipe (`--recipe recipe.json`)
"""

import argparse
import json
import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(r"c:\Users\alios\Downloads\anatolia_video_factory")
CATALOG_PATH = BASE_DIR / "analysis" / "catalog.json"
CLIPS_DIR = BASE_DIR / "clean_clips"
RENDERS_DIR = BASE_DIR / "renders"


def cut_clip(src: Path, dst: Path, start: float, end: float, normalize_9x16: bool = True, speed: float = 1.0, mute: bool = True):
    dst.parent.mkdir(parents=True, exist_ok=True)
    dur = max(0.3, end - start)
    vf_parts = []
    if normalize_9x16:
        vf_parts.append("scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1")
    if abs(speed - 1.0) > 0.01:
        vf_parts.append(f"setpts={1.0/speed:.4f}*PTS")
    vf = ",".join(vf_parts) if vf_parts else "null"

    cmd = [
        "ffmpeg", "-y", "-loglevel", "error",
        "-ss", f"{start:.2f}",
        "-t", f"{dur:.2f}",
        "-i", str(src),
        "-vf", vf,
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
    ]
    if mute:
        cmd.append("-an")
    else:
        cmd.extend(["-c:a", "aac", "-b:a", "128k"])
    cmd.append(str(dst))
    subprocess.run(cmd, check=True)


def export_clean_broll(min_quality: int = 7, limit: int = 60):
    if not CATALOG_PATH.exists():
        print("Catalog not found yet:", CATALOG_PATH)
        sys.exit(1)
    catalog = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    exported = 0
    for item in catalog:
        if exported >= limit:
            break
        if (item.get("visual_quality") or 0) < min_quality:
            continue
        people_allowed = item.get("people_allowed", False)
        segments = item.get("usable_segments") or []
        if not segments:
            continue
        src = Path(item["video_path"])
        if not src.exists():
            continue
        for idx, seg in enumerate(segments):
            if not people_allowed and seg.get("has_people", False):
                continue
            s = float(seg.get("start", 0))
            e = float(seg.get("end", 0))
            if e - s < 1.0:
                continue
            cat = (item.get("primary_category") or "general").replace(" ", "_").lower()
            out = CLIPS_DIR / cat / f"{item['account']}_{item['id']}_seg{idx+1}_{int(s)}-{int(e)}s.mp4"
            if not out.exists():
                cut_clip(src, out, s, e, normalize_9x16=True, mute=True)
            exported += 1
            print(f"[CLIP {exported}] {out.name}", flush=True)
            if exported >= limit:
                break
    print(f"=== EXPORTED {exported} CLEAN B-ROLL CLIPS -> {CLIPS_DIR} ===")


def render_recipe(recipe_path: Path):
    recipe = json.loads(recipe_path.read_text(encoding="utf-8"))
    catalog = {}
    if CATALOG_PATH.exists():
        for it in json.loads(CATALOG_PATH.read_text(encoding="utf-8")):
            catalog[it["key"]] = it

    RENDERS_DIR.mkdir(parents=True, exist_ok=True)
    tmp_dir = RENDERS_DIR / f".tmp_{recipe_path.stem}"
    tmp_dir.mkdir(exist_ok=True)

    part_files = []
    for i, clip in enumerate(recipe.get("clips", [])):
        key = clip["key"]
        meta = catalog.get(key)
        if not meta:
            raise ValueError(f"Video key not found in catalog: {key}")
        # Strict safety check for NO_PEOPLE accounts
        if not meta.get("people_allowed", False) and clip.get("has_people", False):
            raise ValueError(f"POLICY BLOCK: Cannot use people clip from {key}")
        part = tmp_dir / f"part_{i:03d}.mp4"
        cut_clip(
            Path(meta["video_path"]),
            part,
            float(clip["start"]),
            float(clip["end"]),
            normalize_9x16=True,
            speed=float(clip.get("speed", 1.0)),
            mute=True,
        )
        part_files.append(part)

    concat_txt = tmp_dir / "concat.txt"
    concat_txt.write_text("\n".join(f"file '{p.as_posix()}'" for p in part_files), encoding="utf-8")
    out_mp4 = RENDERS_DIR / f"{recipe.get('output_name', recipe_path.stem)}.mp4"

    cmd = [
        "ffmpeg", "-y", "-loglevel", "error",
        "-f", "concat", "-safe", "0", "-i", str(concat_txt),
        "-c", "copy",
        str(out_mp4),
    ]
    subprocess.run(cmd, check=True)
    print(f"=== RENDERED REMIX: {out_mp4} ===")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--export-broll", action="store_true")
    ap.add_argument("--min-quality", type=int, default=7)
    ap.add_argument("--limit", type=int, default=60)
    ap.add_argument("--recipe", type=Path)
    args = ap.parse_args()

    if args.export_broll:
        export_clean_broll(args.min_quality, args.limit)
    elif args.recipe:
        render_recipe(args.recipe)
    else:
        ap.print_help()


if __name__ == "__main__":
    main()
