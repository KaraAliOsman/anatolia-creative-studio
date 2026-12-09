#!/usr/bin/env python3
"""
Automated Brand DNA & Design Token Extractor for Anatolia Concept Creative Agents.
Given any list of brand URLs, automatically extracts:
  - Font families (Google Fonts, Typekit, @font-face, CSS font-family rules)
  - Color palettes (CSS custom properties, hex/rgb frequencies, dark/light/accent tokens)
  - Button / badge / offer styling patterns (border-radius, letter-spacing, uppercase rules)
  - Hero & offer copywriting snippets (H1/H2, promo banners, CTAs)
Respects HTTP status & never attempts to bypass CAPTCHAs or anti-bot walls.
Saves per-brand JSON + consolidated raw_brand_dna.json.
"""

import collections
import concurrent.futures
import json
import re
from pathlib import Path
from urllib.parse import urljoin

import httpx
from lxml import html as lxml_html

BASE_DIR = Path(r"c:\Users\alios\Downloads\anatolia_video_factory\brand_references")
OUT_RAW = BASE_DIR / "raw_brand_dna.json"
PER_BRAND_DIR = BASE_DIR / "extracted_sites"
PER_BRAND_DIR.mkdir(parents=True, exist_ok=True)

BRANDS = [
    {"id": "nordic_knots", "name": "Nordic Knots", "country": "Suecia", "url": "https://nordicknots.com/us", "role": "Quiet Luxury Scandi Rugs"},
    {"id": "beni_rugs", "name": "Beni Rugs", "country": "Marruecos / EE.UU.", "url": "https://www.benirugs.com", "role": "Artisanal Craft + Modern Cool"},
    {"id": "ruggable", "name": "Ruggable", "country": "EE.UU.", "url": "https://ruggable.com", "role": "Performance Offers & Conversion"},
    {"id": "cc_tapis", "name": "cc-tapis", "country": "Italia (Milán)", "url": "https://www.cc-tapis.com", "role": "High-Art Editorial Anti-Beige"},
    {"id": "jaipur_rugs", "name": "Jaipur Rugs", "country": "India", "url": "https://www.jaipurrugs.com", "role": "Artisan Heritage & Prestige"},
    {"id": "nanimarquina", "name": "Nanimarquina", "country": "España (Barcelona)", "url": "https://nanimarquina.com", "role": "Architectural Rug Authority"},
    {"id": "zara_home", "name": "Zara Home", "country": "España", "url": "https://www.zarahome.com/us/", "role": "Editorial Seasonal Luxury"},
    {"id": "aesop", "name": "Aesop", "country": "Australia / Global", "url": "https://www.aesop.com", "role": "Quiet Minimalist Luxury"},
    {"id": "jacquemus", "name": "Jacquemus", "country": "Francia", "url": "https://www.jacquemus.com", "role": "Surreal Outdoor Luxury"},
    {"id": "loewe", "name": "Loewe", "country": "España", "url": "https://www.loewe.com", "role": "Craft Luxury + Bold Editorial"},
    {"id": "bang_olufsen", "name": "Bang & Olufsen", "country": "Dinamarca", "url": "https://www.bang-olufsen.com/en/us", "role": "Dark Luxury Macro & Sound"},
    {"id": "studio_mcgee", "name": "McGee & Co.", "country": "EE.UU.", "url": "https://www.mcgeeandco.com", "role": "Warm Aspirational Interiors"},
]

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9,es;q=0.8",
}

HEX_RE = re.compile(r"#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b")
FONT_FAMILY_RE = re.compile(r"font-family\s*:\s*([^;}{]+)", re.I)
FONT_FACE_RE = re.compile(r"@font-face\s*\{[^}]*font-family\s*:\s*['\"]?([^;'\"}]+)", re.I | re.S)
CSS_VAR_COLOR_RE = re.compile(r"(--[a-zA-Z0-9_-]*(?:color|bg|text|accent|brand|primary|secondary|surface|gold|dark|light|promo|sale|badge)[a-zA-Z0-9_-]*)\s*:\s*([^;}{]+)", re.I)
RADIUS_RE = re.compile(r"border-radius\s*:\s*([^;}{]+)", re.I)
TRACKING_RE = re.compile(r"letter-spacing\s*:\s*([^;}{]+)", re.I)
GOOGLE_FONTS_RE = re.compile(r"fonts\.googleapis\.com/css2?\?([^\"'\s>]+)", re.I)


def normalize_hex(h: str) -> str:
    h = h.lower()
    if len(h) == 4:
        return "#" + "".join(c * 2 for c in h[1:])
    return h


def clean_font_name(raw: str) -> list[str]:
    generics = {"sans-serif", "serif", "monospace", "inherit", "initial", "unset", "system-ui", "-apple-system", "blinkmacsystemfont", "segoe ui", "arial", "helvetica", "helvetica neue", "times new roman", "var(--", "ui-sans-serif", "ui-serif", "apple color emoji", "segoe ui emoji"}
    out = []
    for part in raw.split(","):
        p = part.strip().strip("'\"").strip()
        pl = p.lower()
        if not p or len(p) > 45 or pl in generics or pl.startswith("var(") or "!" in p:
            continue
        out.append(p)
    return out


def extract_brand(brand: dict) -> dict:
    url = brand["url"]
    res = {
        **brand,
        "status": "error",
        "http_status": None,
        "title": "",
        "meta_description": "",
        "google_fonts": [],
        "font_faces": [],
        "top_css_fonts": [],
        "top_hex_colors": [],
        "css_color_vars": {},
        "top_border_radii": [],
        "top_letter_spacing": [],
        "headings_sample": [],
        "promo_offer_snippets": [],
        "cta_buttons_sample": [],
    }

    try:
        with httpx.Client(headers=HEADERS, follow_redirects=True, timeout=18.0) as client:
            r = client.get(url)
            res["http_status"] = r.status_code
            body = r.text or ""
            # Check for bot/captcha walls politely
            low = body.lower()
            if r.status_code in (403, 429, 503) or "cf-turnstile" in low or "verify you are human" in low or "perimeterx" in low or "datadome" in low:
                res["status"] = f"blocked_http_{r.status_code}"
                return res

            tree = lxml_html.fromstring(body)
            title = tree.xpath("string(//title)").strip()
            res["title"] = title[:160]
            md = tree.xpath("//meta[@name='description']/@content")
            res["meta_description"] = (md[0].strip()[:240]) if md else ""

            # Headings & promo banners & CTAs
            h_texts = []
            for xp in ("//h1", "//h2", "//h3"):
                for el in tree.xpath(xp)[:10]:
                    t = " ".join(el.text_content().split())
                    if 3 <= len(t) <= 120 and t not in h_texts:
                        h_texts.append(t)
            res["headings_sample"] = h_texts[:14]

            # Promo/offer snippets
            promo_kw = re.compile(r"\b(off|sale|save|%|free|shipping|new|collection|shop|code|promo|limited|exclusive|descuento|env[ií]o)\b", re.I)
            promos = []
            for el in tree.xpath("//*[self::a or self::p or self::span or self::div or self::button]")[:450]:
                if len(el) > 2:
                    continue
                t = " ".join(el.text_content().split())
                if 6 <= len(t) <= 100 and promo_kw.search(t) and t not in promos:
                    promos.append(t)
            res["promo_offer_snippets"] = promos[:15]

            # CTA buttons
            ctas = []
            for el in tree.xpath("//a[contains(@class,'btn') or contains(@class,'button') or contains(@class,'cta')] | //button")[:60]:
                t = " ".join(el.text_content().split())
                if 2 <= len(t) <= 40 and t not in ctas:
                    ctas.append(t)
            res["cta_buttons_sample"] = ctas[:15]

            # Collect CSS text (inline <style> + up to 4 linked stylesheets)
            css_blobs = [el.text_content() for el in tree.xpath("//style")]
            css_links = tree.xpath("//link[@rel='stylesheet']/@href")
            gfonts = set()
            for href in css_links:
                if "fonts.googleapis.com" in href:
                    m = GOOGLE_FONTS_RE.search(href)
                    if m:
                        gfonts.add(m.group(1)[:180])
            for m in GOOGLE_FONTS_RE.findall(body):
                gfonts.add(m[:180])
            res["google_fonts"] = sorted(gfonts)

            fetched_css = 0
            for href in css_links:
                if fetched_css >= 4:
                    break
                if "fonts.googleapis.com" in href:
                    continue
                full = urljoin(str(r.url), href)
                try:
                    cr = client.get(full, timeout=10.0)
                    if cr.status_code == 200 and len(cr.text) < 1_500_000:
                        css_blobs.append(cr.text)
                        fetched_css += 1
                except Exception:
                    pass

            all_css = "\n".join(css_blobs)

            # Extract fonts
            ffaces = []
            for m in FONT_FACE_RE.findall(all_css):
                f = m.strip().strip("'\"")
                if f and f not in ffaces and len(f) < 50:
                    ffaces.append(f)
            res["font_faces"] = ffaces[:15]

            font_counter = collections.Counter()
            for raw in FONT_FAMILY_RE.findall(all_css):
                for fn in clean_font_name(raw):
                    font_counter[fn] += 1
            res["top_css_fonts"] = [f for f, _ in font_counter.most_common(12)]

            # Extract colors
            hex_counter = collections.Counter()
            for h in HEX_RE.findall(all_css):
                nh = normalize_hex(h)
                hex_counter[nh] += 1
            res["top_hex_colors"] = [h for h, _ in hex_counter.most_common(20)]

            vars_map = {}
            for k, v in CSS_VAR_COLOR_RE.findall(all_css):
                v_clean = v.strip()[:40]
                if k not in vars_map and len(vars_map) < 25:
                    vars_map[k] = v_clean
            res["css_color_vars"] = vars_map

            # Radii & letter spacing
            rad_counter = collections.Counter(x.strip()[:25] for x in RADIUS_RE.findall(all_css))
            res["top_border_radii"] = [k for k, _ in rad_counter.most_common(6)]
            trk_counter = collections.Counter(x.strip()[:25] for x in TRACKING_RE.findall(all_css))
            res["top_letter_spacing"] = [k for k, _ in trk_counter.most_common(6)]

            res["status"] = "ok"
    except Exception as e:
        res["status"] = f"error: {str(e)[:120]}"

    (PER_BRAND_DIR / f"{brand['id']}.json").write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    return res


def main():
    print(f"=== EXTRACTING LIVE BRAND DNA FROM {len(BRANDS)} GLOBAL BENCHMARK BRANDS ===", flush=True)
    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        futs = [ex.submit(extract_brand, b) for b in BRANDS]
        for fut in concurrent.futures.as_completed(futs):
            r = fut.result()
            results.append(r)
            print(
                f"[{r['status']:16}] {r['name']:18} | fonts={r['font_faces'][:3] or r['top_css_fonts'][:3]} | "
                f"colors={r['top_hex_colors'][:6]} | promos={len(r['promo_offer_snippets'])}",
                flush=True,
            )

    results.sort(key=lambda x: [b["id"] for b in BRANDS].index(x["id"]))
    OUT_RAW.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"=== SAVED RAW BRAND DNA -> {OUT_RAW} ===", flush=True)


if __name__ == "__main__":
    main()
