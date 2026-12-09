#!/usr/bin/env python3
"""
Anti-Strobe Single-Take Shot Finder for Anatolia Video Factory.
Scans our top clean (no burned-in text, Q>=7, policy-usable) videos with FFmpeg `scdet`
to discover GENUINELY UNBROKEN, CONTINUOUS SINGLE-TAKE SHOTS (>= 3.8s long) that contain
ZERO internal strobe cuts and strictly respect the NO_PEOPLE policy per account.
Saves `analysis/unbroken_long_shots.json` so editors and cinema_director_renderer.py
ONLY build slow, breathable, luxury commercials from true continuous camera moves.
"""

import concurrent.futures
import json
import re
import subprocess
from pathlib import Path

BASE_DIR = Path(r"c:\Users\alios\Downloads\anatolia_video_factory")
CATALOG_PATH = BASE_DIR / "analysis" / "catalog.json"
OUT_PATH = BASE_DIR / "analysis" / "unbroken_long_shots.json"

SCDET_RE = re.compile(r"lavfi\.scd\.time:\s*([0-9.]+)")


def intersect_intervals(a_start, a_end, b_start, b_end):
    s = max(a_start, b_start)
    e = min(a_end, b_end)
    return (round(s, 2), round(e, 2)) if e - s >= 3.8 else None


def scan_video(item: dict) -> list[dict]:
    mp4 = Path(item["video_path"])
    if not mp4.exists():
        return []
    dur = float(item.get("duration") or 0)
    if dur < 4.0:
        return []

    # Detect internal scene cuts
    proc = subprocess.run(
        ["ffmpeg", "-i", str(mp4), "-vf", "scdet=threshold=12:sc_pass=0", "-f", "null", "-"],
        capture_output=True, text=True, timeout=45, encoding="utf-8", errors="replace"
    )
    cuts = sorted(set(round(float(m), 2) for m in SCDET_RE.findall(proc.stderr)))
    boundaries = [0.0] + [c for c in cuts if 0.2 < c < dur - 0.2] + [dur]

    # Build continuous single-take spans (trim 0.15s safety margin at cut edges)
    raw_spans = []
    for i in range(len(boundaries) - 1):
        s = boundaries[i] + (0.15 if i > 0 else 0.05)
        e = boundaries[i + 1] - (0.15 if i < len(boundaries) - 2 else 0.05)
        if e - s >= 3.8:
            raw_spans.append((round(s, 2), round(e, 2)))

    if not raw_spans:
        return []

    # Intersect with policy-safe usable_segments from our visual analysis!
    people_allowed = bool(item.get("people_allowed", False))
    safe_segs = [
        seg for seg in (item.get("usable_segments") or [])
        if people_allowed or not seg.get("has_people", False)
    ]
    # If whole video is USABLE_CLEAN_NO_PEOPLE (zero people anywhere), allow full span too
    if item.get("policy_status") == "USABLE_CLEAN_NO_PEOPLE" and not safe_segs:
        safe_segs = [{"start": 0.0, "end": dur, "has_people": False, "desc": item.get("summary_es", "")[:80]}]

    found = []
    for rs, re_ in raw_spans:
        for seg in safe_segs:
            hit = intersect_intervals(rs, re_, float(seg["start"]), float(seg["end"]))
            if hit:
                hs, he = hit
                found.append({
                    "key": item["key"],
                    "account": item["account"],
                    "policy_status": item["policy_status"],
                    "people_allowed": people_allowed,
                    "has_people": bool(seg.get("has_people", False)),
                    "primary_category": item["primary_category"],
                    "visual_quality": item.get("visual_quality", 0),
                    "hook_potential": item.get("hook_potential", 0),
                    "start": hs,
                    "end": he,
                    "span_dur": round(he - hs, 2),
                    "rug_styles": item.get("rug_styles") or [],
                    "dominant_colors": item.get("dominant_colors") or [],
                    "camera_motion": item.get("camera_motion", ""),
                    "desc": seg.get("desc", ""),
                    "summary_es": item.get("summary_es", ""),
                    "video_path": item["video_path"],
                })
                break
    return found


def main():
    cat = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    candidates = [
        c for c in cat
        if not c.get("duplicate_of")
        and c["policy_status"] != "BLOCKED_HAS_PEOPLE"
        and not c.get("burned_in_text")
        and (c.get("visual_quality") or 0) >= 7
        and (c.get("duration") or 0) >= 4.2
    ]
    print(f"=== SCANNING {len(candidates)} TOP CLEAN VIDEOS FOR UNBROKEN SINGLE-TAKE SHOTS (>= 3.8s) ===", flush=True)
    all_shots = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        for shots in ex.map(scan_video, candidates):
            all_shots.extend(shots)

    all_shots.sort(key=lambda x: (x["visual_quality"], x["span_dur"], x["hook_potential"]), reverse=True)
    OUT_PATH.write_text(json.dumps(all_shots, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"=== FOUND {len(all_shots)} UNBROKEN SINGLE-TAKE SHOTS -> {OUT_PATH} ===", flush=True)
    for s in all_shots[:25]:
        tag = "P_OK" if s["has_people"] else "CLEAN"
        print(f"  {s['key']:36} | {s['start']:5.1f}-{s['end']:5.1f}s ({s['span_dur']:4.1f}s) | {tag:5} | Q={s['visual_quality']} | {s['primary_category']:18} | {s['desc'][:70]}")


if __name__ == "__main__":
    main()
