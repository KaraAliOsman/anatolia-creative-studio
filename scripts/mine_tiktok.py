#!/usr/bin/env python3
import collections
import json
from pathlib import Path

cat = json.loads(Path(r"c:\Users\alios\Downloads\anatolia_video_factory\analysis\catalog.json").read_text(encoding="utf-8"))
tt = [c for c in cat if not c.get("duplicate_of") and c["account"].startswith("tt_") and c["policy_status"] != "BLOCKED_HAS_PEOPLE"]
print(f"=== USABLE UNIQUE TIKTOK VIDEOS: {len(tt)} ===")
print("By account:", dict(collections.Counter(c["account"] for c in tt)))
print("By category:", dict(collections.Counter(c["primary_category"] for c in tt)))
print("Clean NO_TXT TikTok:", sum(1 for c in tt if not c.get("burned_in_text")))

print("\n=== TOP 45 TIKTOK GEMS ===")
tt.sort(key=lambda x: (not x.get("burned_in_text"), x.get("visual_quality", 0), x.get("hook_potential", 0)), reverse=True)
for it in tt[:45]:
    segs = [s for s in (it.get("usable_segments") or []) if it["people_allowed"] or not s.get("has_people")]
    s_str = " ; ".join(f"{s['start']}-{s['end']}s({'P' if s.get('has_people') else 'C'})" for s in segs[:2])
    txt = "TXT" if it.get("burned_in_text") else "NO_TXT"
    print(f"{it['key']} | {it['policy_status'][:14]} | {it['primary_category']:22} | Q={it['visual_quality']} H={it['hook_potential']} | {txt:6} | {it['duration']}s | segs=[{s_str}] | {it['summary_es'][:150]}")

print("\n=== SPECIAL / RARE TIKTOK TOPICS (lavado, limpieza, mascota, entrega, medida, exterior, antes/despues, etc.) ===")
kws = ["lavad", "limp", "agua", "manch", "perro", "gato", "mascota", "beb", "env", "entreg", "transp", "camion", "calle", "exterior", "antes", "despu", "medida", "recibidor", "dormitorio", "pasillo", "fleco", "reverso", "antidesliz"]
for it in tt:
    blob = (it.get("summary_es", "") + " " + " ".join(it.get("rug_styles") or []) + " " + it.get("caption", "")).lower()
    hits = [k for k in kws if k in blob]
    if hits:
        txt = "TXT" if it.get("burned_in_text") else "NO_TXT"
        print(f"  [{','.join(hits[:3])}] {it['key']} | Q={it['visual_quality']} H={it['hook_potential']} | {txt} | {it['summary_es'][:150]}")
