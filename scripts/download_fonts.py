#!/usr/bin/env python3
"""
Downloads ready-to-use .ttf fonts (free/OFL via Google Fonts API) mapped directly
to the real production typography extracted from our 12 global benchmark brands.
Saves directly into brand_references/fonts/ for FFmpeg, Pillow, Canva, CapCut, and AI agents.
"""

import re
from pathlib import Path
import httpx

FONTS_DIR = Path(r"c:\Users\alios\Downloads\anatolia_video_factory\brand_references\fonts")
FONTS_DIR.mkdir(parents=True, exist_ok=True)

# Using a non-woff2 User-Agent tells Google Fonts CSS API to return direct .ttf URLs!
TTF_HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; GoogleFontsTTF/1.0)",
}

FONT_SPECS = [
    ("Cormorant Garamond", "CormorantGaramond", "400;600;700", True),
    ("Playfair Display", "PlayfairDisplay", "400;600;700", True),
    ("Manrope", "Manrope", "400;600;700;800", False),
    ("Jost", "Jost", "300;400;500;600;700", False),
    ("Instrument Sans", "InstrumentSans", "400;500;600;700", False),
    ("Inter", "Inter", "400;500;600;700", False),
    ("Space Mono", "SpaceMono", "400;700", False),
    ("Oswald", "Oswald", "500;600;700", False),
]

BLOCK_RE = re.compile(r"@font-face\s*\{([^}]+)\}", re.S)
URL_RE = re.compile(r"url\((https://[^)]+\.ttf)\)")
WEIGHT_RE = re.compile(r"font-weight:\s*(\d+)")
STYLE_RE = re.compile(r"font-style:\s*(\w+)")

WEIGHT_NAMES = {
    "300": "Light",
    "400": "Regular",
    "500": "Medium",
    "600": "SemiBold",
    "700": "Bold",
    "800": "ExtraBold",
}

def main():
    downloaded = []
    with httpx.Client(headers=TTF_HEADERS, follow_redirects=True, timeout=20.0) as client:
        for fam, prefix, weights, has_italic in FONT_SPECS:
            q_fam = fam.replace(" ", "+")
            if has_italic:
                wlist = weights.split(";")
                tuples = ";".join([f"0,{w}" for w in wlist] + [f"1,{w}" for w in ("400", "600")])
                url = f"https://fonts.googleapis.com/css2?family={q_fam}:ital,wght@{tuples}&display=swap"
            else:
                url = f"https://fonts.googleapis.com/css2?family={q_fam}:wght@{weights}&display=swap"

            r = client.get(url)
            if r.status_code != 200:
                print(f"[FAIL CSS] {fam}: HTTP {r.status_code}")
                continue

            blocks = BLOCK_RE.findall(r.text)
            for b in blocks:
                um = URL_RE.search(b)
                wm = WEIGHT_RE.search(b)
                sm = STYLE_RE.search(b)
                if not um:
                    continue
                ttf_url = um.group(1)
                w = wm.group(1) if wm else "400"
                st = sm.group(1) if sm else "normal"
                wname = WEIGHT_NAMES.get(w, w)
                suffix = f"{wname}Italic" if st == "italic" else wname
                out_file = FONTS_DIR / f"{prefix}-{suffix}.ttf"
                if out_file.exists() and out_file.stat().st_size > 10_000:
                    downloaded.append(out_file.name)
                    continue
                fr = client.get(ttf_url)
                if fr.status_code == 200 and len(fr.content) > 10_000:
                    out_file.write_bytes(fr.content)
                    downloaded.append(out_file.name)
                    print(f"[OK] {out_file.name} ({len(fr.content)//1024} KB)")

    print(f"=== TOTAL READY-TO-USE .TTF FONTS: {len(downloaded)} -> {FONTS_DIR} ===")

if __name__ == "__main__":
    main()
