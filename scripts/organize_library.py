#!/usr/bin/env python3
"""
Organizes the analyzed Anatolia Video Factory catalog:
1. Prints deep creative mining stats (best clean no-text clips per category, colors, styles, segments)
2. Builds organized hardlink views (zero extra disk space) under organized/by_policy and organized/by_category
3. Generates an interactive filterable HTML visual dashboard (`gallery.html`) showing all 222 unique
   videos with their 3x3 contact sheets, policy badges, clean timestamp segments, and filters.
"""

import collections
import json
import os
import shutil
from pathlib import Path

BASE_DIR = Path(r"c:\Users\alios\Downloads\anatolia_video_factory")
CATALOG_PATH = BASE_DIR / "analysis" / "catalog.json"
ORG_DIR = BASE_DIR / "organized"
GALLERY_HTML = BASE_DIR / "gallery.html"


def safe_link(src: Path, dst: Path):
    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.exists():
        return
    try:
        os.link(src, dst)
    except Exception:
        shutil.copy2(src, dst)


def build_organized_views(unique_items: list[dict]):
    if ORG_DIR.exists():
        shutil.rmtree(ORG_DIR, ignore_errors=True)
    for it in unique_items:
        src = Path(it["video_path"])
        if not src.exists():
            continue
        pol = it["policy_status"]
        cat = it["primary_category"]
        q = it.get("visual_quality", 0)
        txt = "CLEAN" if not it.get("burned_in_text") else "TEXT"
        fname = f"Q{q}_{txt}_{it['account']}_{it['id']}.mp4"

        # 1) By policy
        safe_link(src, ORG_DIR / "01_por_politica" / pol / fname)
        # 2) By category (only policy-usable!)
        if pol != "BLOCKED_HAS_PEOPLE":
            safe_link(src, ORG_DIR / "02_por_categoria" / cat / fname)
        # 3) Goldmine: Clean B-roll (no burned-in text, Q>=7, policy-safe)
        if pol != "BLOCKED_HAS_PEOPLE" and not it.get("burned_in_text") and q >= 7:
            sub = "solo_alfombras_sin_personas" if not it.get("has_people_anywhere") else (
                "recortar_sin_personas_IG" if not it["people_allowed"] else "con_personas_FB_permitido"
            )
            safe_link(src, ORG_DIR / "03_oro_broll_sin_texto" / sub / fname)


def build_gallery_html(unique_items: list[dict]):
    # Prepare lightweight embedded JSON with relative paths for contact sheets and videos
    rows = []
    for it in unique_items:
        rel_sheet = Path(it["sheet_path"]).relative_to(BASE_DIR).as_posix()
        rel_video = Path(it["video_path"]).relative_to(BASE_DIR).as_posix()
        safe_segs = [
            s for s in (it.get("usable_segments") or [])
            if it["people_allowed"] or not s.get("has_people")
        ]
        rows.append({
            "key": it["key"],
            "account": it["account"],
            "people_allowed": it["people_allowed"],
            "policy_status": it["policy_status"],
            "category": it["primary_category"],
            "q": it.get("visual_quality", 0),
            "h": it.get("hook_potential", 0),
            "dur": it.get("duration", 0),
            "txt": bool(it.get("burned_in_text")),
            "has_people": bool(it.get("has_people_anywhere")),
            "styles": it.get("rug_styles") or [],
            "colors": it.get("dominant_colors") or [],
            "motion": it.get("camera_motion", ""),
            "summary": it.get("summary_es", ""),
            "segs": safe_segs,
            "sheet": rel_sheet,
            "video": rel_video,
        })

    data_json = json.dumps(rows, ensure_ascii=False)
    html = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8" />
<title>Anatolia Video Factory — Catálogo Visual ({len(rows)} Videos Únicos)</title>
<style>
  :root {{ --bg:#0d0e12; --card:#161820; --border:#272a36; --text:#eef0f6; --muted:#9aa0b4; --accent:#d4a853; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif; background:var(--bg); color:var(--text); padding:20px; }}
  h1 {{ margin:0 0 6px; font-size:22px; color:var(--accent); }}
  .sub {{ color:var(--muted); margin-bottom:16px; font-size:14px; }}
  .bar {{ display:flex; flex-wrap:wrap; gap:10px; background:var(--card); padding:14px; border-radius:12px; border:1px solid var(--border); margin-bottom:18px; position:sticky; top:8px; z-index:10; }}
  select, input {{ background:#0d0e12; color:var(--text); border:1px solid var(--border); padding:8px 10px; border-radius:8px; font-size:13px; }}
  .count {{ margin-left:auto; align-self:center; font-weight:700; color:var(--accent); }}
  .grid {{ display:grid; grid-template-columns:repeat(auto-fill, minmax(360px, 1fr)); gap:16px; }}
  .card {{ background:var(--card); border:1px solid var(--border); border-radius:12px; overflow:hidden; display:flex; flex-direction:column; }}
  .card img {{ width:100%; display:block; cursor:pointer; background:#000; }}
  .body {{ padding:12px; font-size:13px; display:flex; flex-direction:column; gap:6px; }}
  .top {{ display:flex; justify-content:space-between; align-items:center; gap:6px; flex-wrap:wrap; }}
  .key {{ font-family:monospace; font-weight:700; font-size:12px; color:#fff; }}
  .badges {{ display:flex; flex-wrap:wrap; gap:5px; }}
  .b {{ padding:2px 7px; border-radius:999px; font-size:11px; font-weight:600; }}
  .b-full {{ background:#1d4ed8; color:#dbeafe; }}
  .b-clean {{ background:#15803d; color:#dcfce7; }}
  .b-trim {{ background:#a16207; color:#fef9c3; }}
  .b-block {{ background:#b91c1c; color:#fee2e2; }}
  .b-cat {{ background:#272a36; color:#e2e8f0; }}
  .b-notxt {{ background:#0f766e; color:#ccfbf1; }}
  .b-txt {{ background:#4c1d95; color:#ede9fe; }}
  .summary {{ color:#d4d8e4; line-height:1.4; }}
  .meta {{ color:var(--muted); font-size:12px; }}
  .segs {{ background:#0d0e12; padding:7px 9px; border-radius:8px; font-size:11.5px; color:#cbd5e1; }}
  a.btn {{ display:inline-block; margin-top:4px; color:var(--accent); text-decoration:none; font-weight:600; font-size:12px; }}
</style>
</head>
<body>
<h1>Anatolia Video Factory — Biblioteca Visual Analizada</h1>
<div class="sub">308 videos descargados &middot; {len(rows)} videos únicos analizados fotograma a fotograma &middot; Regla de personas aplicada automáticamente</div>
<div class="bar">
  <select id="fAcc"><option value="">Todas las cuentas</option></select>
  <select id="fPol">
    <option value="">Todas las políticas</option>
    <option value="USABLE_FULL">FB Personas Permitidas (Full)</option>
    <option value="USABLE_CLEAN_NO_PEOPLE">IG 100% Limpio Sin Personas</option>
    <option value="USABLE_TRIM_ONLY_NO_PEOPLE">IG Recortar Sin Personas</option>
    <option value="BLOCKED_HAS_PEOPLE">IG Bloqueado (Personas)</option>
  </select>
  <select id="fCat"><option value="">Todas las categorías</option></select>
  <select id="fTxt">
    <option value="">Texto: Todos</option>
    <option value="no">Sin texto quemado (B-roll puro)</option>
    <option value="yes">Con texto quemado</option>
  </select>
  <select id="fQ">
    <option value="0">Calidad: Todas</option>
    <option value="8">Calidad &ge; 8 (Top)</option>
    <option value="7">Calidad &ge; 7</option>
  </select>
  <input id="fSearch" placeholder="Buscar estilo, color, resumen..." size="24" />
  <div class="count" id="cnt"></div>
</div>
<div class="grid" id="grid"></div>
<script>
const DATA = {data_json};
const accs = [...new Set(DATA.map(x => x.account))].sort();
const cats = [...new Set(DATA.map(x => x.category))].sort();
accs.forEach(a => fAcc.innerHTML += `<option value="${{a}}">${{a}}</option>`);
cats.forEach(c => fCat.innerHTML += `<option value="${{c}}">${{c}}</option>`);
function polBadge(p) {{
  if (p==='USABLE_FULL') return '<span class="b b-full">FB Personas OK</span>';
  if (p==='USABLE_CLEAN_NO_PEOPLE') return '<span class="b b-clean">IG 100% Sin Personas</span>';
  if (p==='USABLE_TRIM_ONLY_NO_PEOPLE') return '<span class="b b-trim">IG Solo Tramos Limpios</span>';
  return '<span class="b b-block">BLOQUEADO (Personas)</span>';
}}
function render() {{
  const acc = fAcc.value, pol = fPol.value, cat = fCat.value, txt = fTxt.value, minQ = +fQ.value, q = fSearch.value.toLowerCase();
  const list = DATA.filter(x =>
    (!acc || x.account===acc) &&
    (!pol || x.policy_status===pol) &&
    (!cat || x.category===cat) &&
    (!txt || (txt==='no' ? !x.txt : x.txt)) &&
    (x.q >= minQ) &&
    (!q || (x.summary+' '+x.styles.join(' ')+' '+x.colors.join(' ')+' '+x.motion+' '+x.key).toLowerCase().includes(q))
  );
  cnt.textContent = list.length + ' videos';
  grid.innerHTML = list.map(x => `
    <div class="card">
      <a href="${{x.video}}" target="_blank"><img loading="lazy" src="${{x.sheet}}" alt="${{x.key}}" /></a>
      <div class="body">
        <div class="top">
          <span class="key">${{x.key}}</span>
          <span class="meta">Q:${{x.q}}/10 &middot; Hook:${{x.h}}/10 &middot; ${{x.dur}}s</span>
        </div>
        <div class="badges">
          ${{polBadge(x.policy_status)}}
          <span class="b b-cat">${{x.category}}</span>
          ${{x.txt ? '<span class="b b-txt">Texto quemado</span>' : '<span class="b b-notxt">B-roll limpio</span>'}}
        </div>
        <div class="summary">${{x.summary}}</div>
        <div class="meta"><b>Estilos:</b> ${{x.styles.join(', ')}} &middot; <b>Colores:</b> ${{x.colors.join(', ')}}</div>
        <div class="meta"><b>Cámara:</b> ${{x.motion}}</div>
        <div class="segs"><b>Segmentos utilizables:</b><br/>${{x.segs.length ? x.segs.map(s => `${{s.start}}s-${{s.end}}s (${{s.has_people ? 'Personas OK' : 'Limpio'}}): ${{s.desc}}`).join('<br/>') : 'Ninguno limpio'}}</div>
        <a class="btn" href="${{x.video}}" target="_blank">Abrir video original &rarr;</a>
      </div>
    </div>
  `).join('');
}}
[fAcc,fPol,fCat,fTxt,fQ].forEach(el => el.onchange = render);
fSearch.oninput = render;
render();
</script>
</body>
</html>"""
    GALLERY_HTML.write_text(html, encoding="utf-8")


def main():
    cat = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    uniq = [c for c in cat if not c.get("duplicate_of")]

    build_organized_views(uniq)
    build_gallery_html(uniq)

    print("=== MASTER CREATIVE MINING REPORT ===")
    print(f"Total cataloged: {len(cat)} | Unique analyzed: {len(uniq)}")
    print("No burned-in text (clean B-roll):", sum(1 for c in uniq if not c.get("burned_in_text")))
    print("Burned-in text:", sum(1 for c in uniq if c.get("burned_in_text")))
    print("Policy breakdown:", dict(collections.Counter(c["policy_status"] for c in uniq)))
    print("Top 15 colors:", collections.Counter(col.lower() for c in uniq for col in (c.get("dominant_colors") or [])).most_common(15))
    print("Top 15 rug styles:", collections.Counter(st.lower() for c in uniq for st in (c.get("rug_styles") or [])).most_common(15))

    by_cat = collections.defaultdict(list)
    for c in uniq:
        if c["policy_status"] == "BLOCKED_HAS_PEOPLE":
            continue
        by_cat[c["primary_category"]].append(c)

    print("\n=== TOP GEMS BY CATEGORY (POLICY-SAFE) ===")
    for k in sorted(by_cat.keys()):
        items = sorted(
            by_cat[k],
            key=lambda x: (not x.get("burned_in_text"), x.get("visual_quality", 0), x.get("hook_potential", 0)),
            reverse=True,
        )
        print(f"\n--- {k} (usable: {len(items)}) ---")
        for it in items[:8]:
            segs = [s for s in (it.get("usable_segments") or []) if it["people_allowed"] or not s.get("has_people")]
            seg_parts = []
            for s in segs[:2]:
                tag = "P_OK" if s.get("has_people") else "CLEAN"
                seg_parts.append(f"{s['start']}-{s['end']}s[{tag}:{s['desc'][:38]}]")
            txt = "TXT" if it.get("burned_in_text") else "NO_TXT"
            print(
                f"  {it['key']} | {it['policy_status']} | Q={it['visual_quality']} H={it['hook_potential']} | "
                f"{txt} | {it['duration']}s | styles={it['rug_styles']} | colors={it['dominant_colors']} | "
                f"segs={' ; '.join(seg_parts)} | {it['summary_es'][:120]}"
            )


if __name__ == "__main__":
    main()
