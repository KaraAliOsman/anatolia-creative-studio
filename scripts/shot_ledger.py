#!/usr/bin/env python3
"""
Shot ledger: which source shots each finished piece used, so new pieces do not keep
reusing the same 10 rooms. Data: analysis/shot_ledger.json

  py -3.14 scripts/shot_ledger.py backfill                     # read engine/specs + scripts/*.py shot lists
  py -3.14 scripts/shot_ledger.py usage --top 25               # the most-used shots (what to avoid)
  py -3.14 scripts/shot_ledger.py pick --store cbba --search comedor --no-people --n 25
                                                                # fresh, clean candidates, least used first
  py -3.14 scripts/shot_ledger.py check engine/specs/X.json --store cbba   # exit 1 if it repeats too much
  py -3.14 scripts/shot_ledger.py register engine/specs/X.json --piece X --store cbba --direction editorial
  py -3.14 scripts/shot_ledger.py directions --store cbba      # art directions used lately (pick another one)
  py -3.14 scripts/shot_ledger.py retire <cuenta/id> ... --reason "..."   # footage the client is tired of

Rules enforced by `check` (also printed by `pick`):
  - no shot range that the same store used in its last 6 pieces
  - at most 25 % of the shots may have been used before anywhere
  - no shot range used 3+ times in total
  - not the same music as the store's last 2 pieces, not the same hook, not 2+ copied text lines, not the same end card style as the last piece
  - at most 40 % of the shots may come from source videos the store used in its last 6 pieces
"""
import argparse
import datetime
import json
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
LEDGER = BASE / "analysis" / "shot_ledger.json"
CATALOG = BASE / "analysis" / "catalog.json"
RECENT_STORE = 6
MAX_REUSED_SHARE = 0.25
MAX_TOTAL_USES = 3


def load():
    if LEDGER.exists():
        return json.loads(LEDGER.read_text(encoding="utf-8"))
    return {"pieces": []}


def save(d):
    LEDGER.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")


def key_of(src):
    """raw/<account>/<id>.mp4 or a full path or 'account/id' -> 'account/id'"""
    s = str(src).replace("\\", "/")
    m = re.search(r"raw/([^/]+)/([^/]+?)(?:\.mp4)?$", s)
    if m:
        return f"{m.group(1)}/{m.group(2)}"
    return s.removesuffix(".mp4")


def overlap(a, b):
    """overlap in seconds between two (in, out) ranges of the same video"""
    return max(0.0, min(a[1], b[1]) - max(a[0], b[0]))


def same_shot(s, t):
    if s["key"] != t["key"]:
        return False
    o = overlap((s["in"], s["out"]), (t["in"], t["out"]))
    shorter = min(s["out"] - s["in"], t["out"] - t["in"]) or 1
    return o / shorter >= 0.4


def shots_from_spec(path):
    spec = json.loads(Path(path).read_text(encoding="utf-8"))
    out = []
    for sh in spec.get("shots", []):
        src = sh.get("src") or sh.get("key")
        a = float(sh.get("in", sh.get("start", 0)))
        b = float(sh.get("out", sh.get("end", a + float(sh.get("dur", 1.5)))))
        out.append({"key": key_of(src), "in": round(a, 2), "out": round(b, 2)})
    return spec, out


def shots_from_script(path):
    txt = Path(path).read_text(encoding="utf-8", errors="ignore")
    rx = re.compile(r'\(\s*"((?:fb|ig|tt)_[A-Za-z0-9_]+/[A-Za-z0-9_\-]+)"\s*,\s*([0-9.]+)\s*,\s*([0-9.]+)')
    out = [{"key": m.group(1), "in": float(m.group(2)), "out": float(m.group(3))} for m in rx.finditer(txt)]
    ranged = {o["key"] for o in out}
    for k in sorted(set(re.findall(r'"((?:fb|ig|tt)_[A-Za-z0-9_]+/[A-Za-z0-9_\-]+)"', txt)) - ranged):
        out.append({"key": k, "in": 0.0, "out": 9999.0})      # named without a range: count the whole video
    return out


def retired(d):
    return set(d.get("retired", []))


def cmd_retire(a):
    d = load()
    cat = json.loads(CATALOG.read_text(encoding="utf-8"))
    keys = set(a.keys)
    for x in cat:                       # retire the near-duplicates too (same footage reposted)
        if x.get("duplicate_of") in a.keys:
            keys.add(x["key"])
        if x["key"] in a.keys and x.get("duplicate_of"):
            keys.add(x["duplicate_of"])
            keys |= {y["key"] for y in cat if y.get("duplicate_of") == x["duplicate_of"]}
    d["retired"] = sorted(retired(d) | keys)
    if a.reason:
        d.setdefault("retired_reason", {}).update({k: a.reason for k in keys})
    save(d)
    print(f"retired {len(keys)} source videos: {sorted(keys)}")


def usage_count(d, shot, store=None, last=None):
    pieces = d["pieces"]
    if store:
        pieces = [p for p in pieces if p.get("store") in (store, "all")]
    if last:
        pieces = pieces[-last:]
    return sum(1 for p in pieces for t in p["shots"] if same_shot(shot, t))


def cmd_backfill(a):
    d = load()
    known = {p["piece"] for p in d["pieces"]}
    added = 0
    for sp in sorted((BASE / "engine" / "specs").glob("*.json")):
        if sp.stem in known:
            continue
        spec, shots = shots_from_spec(sp)
        if shots:
            d["pieces"].append({"piece": sp.stem, "store": spec.get("store", "all"), "direction": spec.get("direction", "desconocida"),
                                "date": datetime.date.fromtimestamp(sp.stat().st_mtime).isoformat(), "source": str(sp.relative_to(BASE)), "shots": shots})
            added += 1
    for py in sorted((BASE / "scripts").glob("*.py")) + sorted((BASE / "recipes").glob("*.json")):
        if py.name == Path(__file__).name or f"script:{py.stem}" in known:
            continue
        shots = shots_from_script(py)
        if len(shots) >= 3 and py.stem not in ("query_assets", "build_catalog", "organize_library", "merge_biblioteca", "generate_recipes"):
            d["pieces"].append({"piece": f"script:{py.stem}", "store": "all", "direction": "desconocida",
                                "date": datetime.date.fromtimestamp(py.stat().st_mtime).isoformat(), "source": str(py.relative_to(BASE)), "shots": shots})
            added += 1
    save(d)
    print(f"ledger: {len(d['pieces'])} pieces ({added} added), {sum(len(p['shots']) for p in d['pieces'])} shot uses")


def cmd_usage(a):
    d = load()
    seen = []
    for p in d["pieces"]:
        for s in p["shots"]:
            if not any(same_shot(s, t) for t in seen):
                seen.append(s)
    rows = sorted(((usage_count(d, s), s) for s in seen), key=lambda r: -r[0])
    print(f"{len(seen)} distinct shots used across {len(d['pieces'])} pieces. Most used:")
    for n, s in rows[:a.top]:
        print(f"  {n}x  {s['key']}  {s['in']:.1f}-{s['out']:.1f}s")


def cmd_pick(a):
    d = load()
    cat = json.loads(CATALOG.read_text(encoding="utf-8"))
    rows = []
    for x in cat:
        if x.get("duplicate_of") or x["policy_status"] == "BLOCKED_HAS_PEOPLE":
            continue
        if a.no_text and x.get("burned_in_text"):
            continue
        if (x.get("visual_quality") or 0) < a.min_q:
            continue
        if a.category and x["primary_category"] != a.category:
            continue
        if a.account and not x["account"].startswith(a.account):
            continue
        if x["key"] in retired(d) or (x.get("duplicate_of") or "") in retired(d):
            continue
        blob = " ".join([x.get("summary_es", ""), " ".join(s.get("desc", "") for s in x.get("usable_segments") or []),
                         " ".join(x.get("rug_styles") or []), " ".join(x.get("dominant_colors") or []), x["primary_category"]]).lower()
        if a.search and not all(w in blob for w in a.search.lower().split()):
            continue
        if a.exclude and any(w in blob for w in a.exclude.lower().split(",")):
            continue
        for s in x.get("usable_segments") or []:
            if a.no_people and (s.get("has_people") or (not x["people_allowed"] and x.get("has_people_anywhere") and s.get("has_people") is not False)):
                continue
            if s["end"] - s["start"] < a.min_dur:
                continue
            shot = {"key": x["key"], "in": s["start"], "out": s["end"]}
            total = usage_count(d, shot)
            recent = usage_count(d, shot, a.store, RECENT_STORE) if a.store else 0
            if recent or total >= MAX_TOTAL_USES:
                continue
            src_recent = bool(a.store) and any(t["key"] == x["key"] for p in [p for p in d["pieces"] if p.get("store") in (a.store, "all")][-RECENT_STORE:] for t in p["shots"])
            rows.append((total + (1 if src_recent else 0), -(x.get("visual_quality") or 0), x["key"], s, x))
    rows.sort(key=lambda r: (r[0], r[1]))
    per_video, shown = {}, 0
    print(f"{len(rows)} fresh candidate segments (least used first, max 2 per source video):")
    for total, _, key, s, x in rows:
        if per_video.get(key, 0) >= 2:
            continue
        per_video[key] = per_video.get(key, 0) + 1
        print(f"- {key} {s['start']}-{s['end']}s | used {total}x | Q={x.get('visual_quality')} | {x['primary_category']} | "
              f"{float(x.get('fps') or 30):.0f}fps | {s.get('desc', '')[:110]}")
        print(f"    sheet16: contact_sheets_16/{key}.jpg")
        shown += 1
        if shown >= a.n:
            break


def hook_text(spec):
    for t in spec.get("texts", []):
        if float(t.get("at", 9)) < 1.0:
            parts = t.get("lines") or t.get("words") or [t.get("text") or t.get("word") or ""]
            return " ".join(p[0] if isinstance(p, list) else str(p) for p in parts).replace("*", "").strip().lower()
    return ""


def copy_lines(spec):
    out = []
    for t in spec.get("texts", []):
        for k in ("text", "sub", "word", "kicker", "label"):
            if isinstance(t.get(k), str) and len(t[k]) > 3:
                out.append(t[k].replace("*", "").strip().lower())
        for l in t.get("lines", []) or []:
            out.append((l[0] if isinstance(l, list) else str(l)).replace("*", "").strip().lower())
    return out


def words(x):
    return set(re.findall(r"[a-záéíóúñ0-9%]+", x.lower())) - {"de", "la", "el", "en", "tu", "y", "a", "con", "para", "los", "las", "es", "un", "una"}


def cmd_check(a):
    d = load()
    spec, shots = shots_from_spec(a.spec)
    me = Path(a.spec).stem
    d["pieces"] = [p for p in d["pieces"] if p["piece"] != me and Path(p.get("source", "")).stem != me]   # never compare a piece with itself
    store = a.store or spec.get("store")
    bad, reused = [], 0
    for s in shots:
        if s["key"] in retired(d):
            bad.append(f"{s['key']}: retired source (the client is tired of this footage)")
        total = usage_count(d, s)
        recent = usage_count(d, s, store, RECENT_STORE) if store else 0
        if total:
            reused += 1
        if recent:
            bad.append(f"{s['key']} {s['in']}-{s['out']}: this store used it in one of its last {RECENT_STORE} pieces")
        elif total >= MAX_TOTAL_USES:
            bad.append(f"{s['key']} {s['in']}-{s['out']}: already used {total} times")
    share = reused / max(1, len(shots))
    recent_keys = {t["key"] for p in [p for p in d["pieces"] if p.get("store") in (store, "all")][-RECENT_STORE:] for t in p["shots"]}
    same_src = sum(1 for s in shots if s["key"] in recent_keys)
    if same_src / max(1, len(shots)) > 0.4:
        bad.append(f"{same_src}/{len(shots)} shots come from source videos this store used in its last {RECENT_STORE} pieces "
                   f"(different seconds of the same room still look like the same video); the limit is 40 %")
    if share > MAX_REUSED_SHARE:
        bad.append(f"{reused}/{len(shots)} shots ({share:.0%}) were used before; the limit is {MAX_REUSED_SHARE:.0%}")
    mine = [p for p in d["pieces"] if p.get("store") in (store, "all")]
    music = (spec.get("music") or {}).get("id", "")
    recent_music = [p.get("music") for p in mine[-2:] if p.get("music")]
    if music and music in recent_music and not spec.get("music_required"):
        bad.append(f"music '{music}' was used in this store's last 2 pieces ({recent_music}): same audio again. Pick another track "
                   f"(or set \"music_required\": true only if the brief names this song)")
    hk = hook_text(spec)
    for p in mine:
        if p.get("hook") and hk and len(words(hk) & words(p["hook"])) >= max(2, 0.6 * len(words(hk))):
            bad.append(f"hook '{hk}' is almost the same as {p['piece']} ('{p['hook']}')")
            break
    old_copy = {c for p in mine[-6:] for c in p.get("copy", [])}
    rep = [c for c in copy_lines(spec) if c in old_copy and len(c) > 12]
    if len(rep) >= 2:
        bad.append(f"{len(rep)} text lines are copied from recent pieces: {rep[:3]}")
    ec = (spec.get("endcard") or {}).get("style", "classic")
    if mine and mine[-1].get("endcard") == ec and ec:
        bad.append(f"end card style '{ec}' is the same as the store's last piece: use classic / split / type / over")
    dirs = [p.get("direction") for p in mine][-3:]
    if spec.get("direction") and spec["direction"] in dirs:
        bad.append(f"direction '{spec['direction']}' was used in this store's last 3 pieces ({dirs}); pick another one")
    if bad:
        print("REPEATS TOO MUCH:")
        for b in bad:
            print("  -", b)
        sys.exit(1)
    print(f"OK: {len(shots)} shots, {reused} reused ({share:.0%}), direction '{spec.get('direction', '?')}'")


def cmd_register(a):
    d = load()
    spec, shots = shots_from_spec(a.spec)
    piece = a.piece or Path(a.spec).stem
    d["pieces"] = [p for p in d["pieces"] if p["piece"] != piece]
    d["pieces"].append({"piece": piece, "store": a.store or spec.get("store", "all"), "direction": a.direction or spec.get("direction", "desconocida"),
                        "date": datetime.date.today().isoformat(), "source": str(a.spec), "shots": shots,
                        "music": (spec.get("music") or {}).get("id", ""), "hook": hook_text(spec),
                        "endcard": (spec.get("endcard") or {}).get("style", "classic"), "copy": copy_lines(spec)})
    save(d)
    print(f"registered {piece}: {len(shots)} shots")


def cmd_directions(a):
    d = load()
    ps = [p for p in d["pieces"] if not a.store or p.get("store") in (a.store, "all")]
    for p in ps[-10:]:
        print(f"{p['date']}  {p['piece']:<45} {p.get('store', ''):<5} {p.get('direction', '')}")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("backfill")
    u = sub.add_parser("usage"); u.add_argument("--top", type=int, default=25)
    p = sub.add_parser("pick")
    p.add_argument("--store"); p.add_argument("--search", default=""); p.add_argument("--exclude", default="")
    p.add_argument("--category"); p.add_argument("--account"); p.add_argument("--no-people", action="store_true")
    p.add_argument("--no-text", action="store_true"); p.add_argument("--min-q", type=int, default=7)
    p.add_argument("--min-dur", type=float, default=1.5); p.add_argument("--n", type=int, default=25)
    c = sub.add_parser("check"); c.add_argument("spec"); c.add_argument("--store")
    r = sub.add_parser("register"); r.add_argument("spec"); r.add_argument("--piece"); r.add_argument("--store"); r.add_argument("--direction")
    dd = sub.add_parser("directions"); dd.add_argument("--store")
    rt = sub.add_parser("retire"); rt.add_argument("keys", nargs="+"); rt.add_argument("--reason", default="")
    a = ap.parse_args()
    {"backfill": cmd_backfill, "usage": cmd_usage, "pick": cmd_pick, "check": cmd_check, "register": cmd_register, "directions": cmd_directions, "retire": cmd_retire}[a.cmd](a)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
