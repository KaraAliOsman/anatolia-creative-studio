#!/usr/bin/env python3
r"""
Downloads the 28 harvested Top International Turkish Luxury Rug & Home-Design Reels
(Stepevi, Dhoku, Haremlique Istanbul, Vakko Home, Beymen, Mudo Concept, Kaşmir Home, Merinos),
runs fast `scdet` shot-cut detection, generates 16-frame (4x4) high-density contact sheets,
and merges them into `brand_references/benchmark_teardowns.json` & `ad_blueprints_teardown.md`
(expanding our global + Turkish benchmark catalog from 48 -> up to 76 Reels!).
"""

import concurrent.futures
import json
import re
import subprocess
from pathlib import Path
import cv2
from PIL import Image, ImageDraw

BASE = Path(r"c:\Users\alios\Downloads\anatolia_video_factory")
REF = BASE / "brand_references"
REELS_DIR = REF / "benchmark_reels"
SHEETS_DIR = REF / "benchmark_sheets_16"
TD_PATH = REF / "benchmark_teardowns.json"
MD_OUT = BASE / "agent_skill" / "anatolia-creative-director" / "references" / "ad_blueprints_teardown.md"

TURKISH_REELS = [
    {"brand": "stepevi", "url": "https://www.instagram.com/stepevicarpets/reel/DgRqybTk7yQ/", "note": "Warm minimal living room with golden retriever on a dark rug and centered thin uppercase STEPEVI wordmark; Original Audio", "archetype": "Minimalismo Turco Internacional (Stepevi)", "grade": "Luz natural cálida y sombras suaves en arquitectura contemporánea", "text": "Wordmark fino STEPEVI centrado en mayúsculas limpias, sin cajas ni adornos", "adapt": "Mostrar una alfombra oscura de Anatolia en sala real cálida con solo el nombre de marca fino sobre el plano vivo."},
    {"brand": "stepevi", "url": "https://www.instagram.com/stepevicarpets/reel/DgMhLwRD16L/", "note": "Heritage craftsmanship meets contemporary rug design showcase for seasonal collection; Original Audio", "archetype": "Herencia Turca & Diseño Contemporáneo (Stepevi)", "grade": "Tonos tierra, piedra y luz de taller/arquitectura sin saturación excesiva", "text": "Tipografía ultra-mínima o ausente dejando hablar a la textura y el oficio", "adapt": "Unir planos macro de medallón turco con salas modernas bolivianas en cortes secos elegantes."},
    {"brand": "stepevi", "url": "https://www.instagram.com/stepevicarpets/reel/Dfyz-z5D46f/", "note": "Textured luxury rugs and warm architectural interiors; audio: Trailblazers of Style", "archetype": "Editorial de Textura & Arquitectura (Stepevi)", "grade": "Paleta arena, nogal y crema con micro-contraste nítido en la fibra", "text": "Cero UI superpuesto durante el recorrido; presencia de marca sobria", "adapt": "Recorrido fluido de texturas en relieve sobre madera/mármol con música moderna de Estambul."},
    {"brand": "stepevi", "url": "https://www.instagram.com/stepevicarpets/reel/DeuIOq9t81I/", "note": "MARKA London x STEPEVI textile installation at the Design Museum exploring design culture", "archetype": "Instalación de Museo & Cultura de Diseño (Stepevi)", "grade": "Iluminación de galería museográfica, contraste contenido y elegante", "text": "Etiqueta mínima de colaboración sin bordes ni fondos falsos", "adapt": "Tratar colecciones especiales de Anatolia Concept como exhibición de arte y diseño."},
    {"brand": "dhoku", "url": "https://www.instagram.com/dhokurugs/reel/DeH7OjsMXv4/", "note": "Architectural Digest press feature with minimalist uppercase 'DHOKU / INTERNATIONAL PRESS' sans-serif over warm neutral backdrop; Corner Café Jazz", "archetype": "Editorial de Prensa & Diseño (Dhoku)", "grade": "Neutros cálidos de revista Architectural Digest", "text": "Sans-serif limpia con espaciado generoso (DHOKU / INTERNATIONAL PRESS), cero cajas", "adapt": "Usar una única línea limpia en sans-serif espaciada + jazz acústico de café sobre sala real."},
    {"brand": "dhoku", "url": "https://www.instagram.com/dhokurugs/reel/DdtyWDnsx1c/", "note": "Dhoku Homes Around the World editorial showcase of handwoven rugs in lived-in interiors", "archetype": "Hogares Reales alrededor del Mundo (Dhoku)", "grade": "Luz de día natural sin filtros pesados, estética orgánica vivida", "text": "Sin texto invasivo; la narrativa ocurre en el ritmo de interiores reales", "adapt": "Serie 'Hogares en Bolivia' alternando salas reales de Cochabamba, Santa Cruz y La Paz."},
    {"brand": "dhoku", "url": "https://www.instagram.com/dhokurugs/reel/DUlUF-SDO24/", "note": "Contemporary rug interior styling with café jazz warmth", "archetype": "Estilismo Contemporáneo Silencioso (Dhoku)", "grade": "Tonos lino, madera natural y luz suave", "text": "Minimalismo absoluto sin flyers ni iconos", "adapt": "Mostrar 3–4 ambientes con alfombras neutras sobre música cálida de trío acústico."},
    {"brand": "dhoku", "url": "https://www.instagram.com/dhokurugs/reel/DAdt1_xg3dj/", "note": "Handwoven geometric kilims in ochre, slate, and crimson with zero on-screen text overlay; audio: Paris '39", "archetype": "Puro Producto y Color Textil (Dhoku)", "grade": "Colores ricos naturales (ocre, pizarra, carmesí) en luz difusa real", "text": "CERO texto en pantalla durante toda la pieza", "adapt": "Dejar que alfombras turcas con carácter (burdeos, azul petróleo, ocre) dominen sin una sola palabra hasta el cierre."},
    {"brand": "haremliqueistanbul", "url": "https://www.instagram.com/haremliqueistanbul/reel/DgsfxWxoFGQ/", "note": "Warm amber editorial tones with deep ambient soundscape", "archetype": "Lujo Otomano Contemporáneo (Haremlique Istanbul)", "grade": "Ámbar cálido, sombras profundas y textura sensorial cinematográfica", "text": "Tipografía serif mínima o ausente; ritmo hipnótico", "adapt": "Tono ideal para colecciones persas/otomanas en penumbra cálida con música ambiental profunda."},
    {"brand": "haremliqueistanbul", "url": "https://www.instagram.com/haremliqueistanbul/reel/Dgh29gMosnE/", "note": "A Season to Treasure festive home textile and gift selection reel", "archetype": "Temporada Festiva sin Cliché (Haremlique Istanbul)", "grade": "Calidez de diciembre elegante (crema, oro suave, textiles nobles)", "text": "Frase poética mínima y sobria; cero adornos rojos chillones", "adapt": "Referencia directa para campañas de Navidad y fin de año en Bolivia con elegancia real."},
    {"brand": "haremliqueistanbul", "url": "https://www.instagram.com/haremliqueistanbul/reel/DgXkTI3A0AU/", "note": "Soft serene neutral palette and understated luxury aesthetic", "archetype": "Quiet Luxury Textil (Haremlique Istanbul)", "grade": "Paleta marfil, lino y grafito suave", "text": "Delicadeza tipográfica sin cajas ni adornos", "adapt": "Ideal para alfombras beige/crema y dormitorios de descanso."},
    {"brand": "haremliqueistanbul", "url": "https://www.instagram.com/haremliqueistanbul/reel/DgP3dRIg8ct/", "note": "Blue-and-white heritage craftsmanship motif with zero on-screen text overlay", "archetype": "Patrimonio Visual Puro (Haremlique Istanbul)", "grade": "Azul cobalto y marfil nítido con estética de palacio contemporáneo", "text": "Cero texto sobre la imagen", "adapt": "Inspiración para presentar medallones azul marino y crema como piezas patrimoniales."},
    {"brand": "vakkohome", "url": "https://www.instagram.com/vakkohome/reel/DS7Be1FjKzF/", "note": "Festive New Year luxury home styling and greeting", "archetype": "Fin de Año de Alta Casa (Vakko Home)", "grade": "Iluminación cálida de cena festiva, brillos controlados y elegancia atemporal", "text": "Firma mínima de casa de lujo al cierre sobre el plano vivo", "adapt": "Inspiración para cierres de año y comedores preparados para recibir familia."},
    {"brand": "vakkohome", "url": "https://www.instagram.com/vakkohome/reel/DSIDqPxDOsV/", "note": "Holiday tabletop and dining arrangement showcase", "archetype": "Mesa y Comedor Festivo (Vakko Home)", "grade": "Calidez de comedor real, cristalería y texturas nobles", "text": "Mínimo o sin texto; ritmo pausado y acogedor", "adapt": "Combinar nuestros comedores 60fps con música cálida de hotel/jazz."},
    {"brand": "vakkohome", "url": "https://www.instagram.com/vakkohome/reel/DRWmByGDERN/", "note": "Macro terracotta backdrop with sculpted green marble and brushed brass, zero text overlay", "archetype": "Macro Sensorial de Materiales (Vakko Home)", "grade": "Terracota, verde mármol y latón cepillado con contraste escultórico", "text": "CERO texto en pantalla", "adapt": "Planos macro puros de borde, fleco y densidad de tejido tratados como escultura."},
    {"brand": "vakkohome", "url": "https://www.instagram.com/vakkohome/reel/DEPrS1YA859/", "note": "Editorial holiday vignette with zero text overlay", "archetype": "Viñeta Editorial de Temporada (Vakko Home)", "grade": "Tonos profundos invernales con acentos clásicos", "text": "Sin texto promocional invasivo", "adapt": "Narrativa visual limpia de temporada que eleva el valor percibido."},
    {"brand": "beymen", "url": "https://www.instagram.com/beymen/reel/Dgjp0kTtVsu/", "note": "Classic serif BEYMEN wordmark on clean off-white ground", "archetype": "Alta Moda Turca Minimalista (Beymen)", "grade": "Blanco roto/marfil editorial con alto contraste limpio", "text": "Serif clásica protagonista sobre papel/fondo limpio — cero adornos AI", "adapt": "Cuando se use placa limpia, usar marfil/papel o video vivo con una sola serif impecable."},
    {"brand": "beymen", "url": "https://www.instagram.com/beymen/reel/DgczRv0IGVs/", "note": "Warm gold-lit luxury seasonal curation with thin uppercase wordmark", "archetype": "Curaduría Festiva Cálida (Beymen)", "grade": "Luz dorada real en escena (no degradado digital falso)", "text": "Micro-wordmark fino en mayúsculas", "adapt": "Iluminación cálida real en sala con tipografía ultra-discreta."},
    {"brand": "beymen", "url": "https://www.instagram.com/beymen/reel/Dgb88x4OijY/", "note": "Tactile architectural close-up of stone, brass and iron for Istanbul boutiques", "archetype": "Detalle Arquitectónico de Boutique (Beymen)", "grade": "Piedra, bronce y luz arquitectónica de Estambul", "text": "Cero texto durante el plano; identidad pura por textura", "adapt": "Abrir con detalles arquitectónicos reales (puerta, mármol, parquet) antes de revelar la alfombra."},
    {"brand": "mudoconcept", "url": "https://www.instagram.com/mudoconcept/reel/DdZbUpqsc9D/", "note": "Interior architecture collaboration styling sofas, rugs, wood, and metal accents", "archetype": "Arquitectura de Interiores Moderna (Mudo Concept)", "grade": "Luz natural moderna, equilibrio entre madera, sofá y alfombra", "text": "Texto mínimo funcional y limpio", "adapt": "Mostrar cómo la alfombra articula sofá, mesa y madera en salas bolivianas reales."},
    {"brand": "mudoconcept", "url": "https://www.instagram.com/mudoconcept/reel/DbxhAkCif0s/", "note": "Kinetic black sans-serif typography over stark white background highlighting minimal furniture", "archetype": "Tipografía Cinética Limpia (Mudo Concept)", "grade": "Blanco puro y negro tinta con ritmo ágil", "text": "Sans-serif negra limpia en movimiento directo — cero gradientes ni SVGs", "adapt": "Para ofertas dinámicas en HyperFrames, usar tipografía cinética pura sobre luz limpia en vez de tarjetas negras doradas."},
    {"brand": "mudoconcept", "url": "https://www.instagram.com/mudoconcept/reel/DgHJ7RxBX2i/", "note": "Clean minimalist editorial tribute reel", "archetype": "Editorial Minimalista (Mudo Concept)", "grade": "Sobrio, nítido y balanceado", "text": "Una sola frase limpia sin decoración", "adapt": "Pausa editorial breve y memorable."},
    {"brand": "kasmir_home", "url": "https://www.instagram.com/kasmir.home/reel/DgdGdl6oQzO/", "note": "Overhead macro of 3D-textured beige rug in diagonal sunlight with clean sans-serif callout ('3 Boyutlu Doku')", "archetype": "Macro Textura 3D + Luz Solar (Kaşmir Halı)", "grade": "Luz solar diagonal real destacando el relieve de la fibra beige", "text": "Una frase corta limpia de 2–3 palabras en sans-serif sin caja", "adapt": "Destacar relieve y suavidad de alfombras turcas con luz real y 2 palabras limpias."},
    {"brand": "kasmir_home", "url": "https://www.instagram.com/kasmir.home/reel/DgqAdkXBtmY/", "note": "Minimalist selection hook with clean dark sans-serif ('Evine yakışanı seç')", "archetype": "Selección de Estilo Limpia (Kaşmir Halı)", "grade": "Luminoso, nítido y directo", "text": "Gancho corto de 3 palabras en sans-serif limpia", "adapt": "Comparativa de 3 estilos en cascada con una sola pregunta corta y elegante."},
    {"brand": "kasmir_home", "url": "https://www.instagram.com/kasmir.home/reel/DgXugkWIZQG/", "note": "Home lifestyle vignette with soft understated sans-serif caption", "archetype": "Lifestyle Hogar Relajado (Kaşmir Halı)", "grade": "Tonos suaves de hogar real con música indie cálida", "text": "Una línea discreta sin caja ni sombra pesada", "adapt": "Escenas cotidianas cálidas de hogar boliviano."},
    {"brand": "merinoshali", "url": "https://www.instagram.com/merinosturkiye/reel/DYCaZxLMCPa/", "note": "Overhead lifestyle shot of textured beige geometric rug (Ritim Koleksiyonu) with book & warm props", "archetype": "Cenital Lifestyle de Colección (Merinos)", "grade": "Luz cálida cenital que resalta la trama geométrica beige", "text": "Firma mínima discreta sin saturar el encuadre", "adapt": "Planos cenitales de desenrollado y textura sobre parquet/madera."},
    {"brand": "merinoshali", "url": "https://www.instagram.com/merinosturkiye/reel/DfWwHS9Rmtn/", "note": "Therapy Koleksiyonu soft neutral tones and serene minimalist living room textures", "archetype": "Calma Minimalista en Sala (Merinos)", "grade": "Paleta neutra luminosa, ritmo suave y respirado", "text": "Nombre de colección limpio y mínimo", "adapt": "Salas neutras modernas con ritmo respirado y música acústica."},
    {"brand": "merinoshali", "url": "https://www.instagram.com/merinosturkiye/reel/Dd6AzJARunp/", "note": "Rodin Koleksiyonu modern geometric lines and balanced neutral color transitions", "archetype": "Geometría Moderna & Ritmo (Merinos)", "grade": "Contrastes arquitectónicos limpios entre gris, arena y madera", "text": "Cero exceso gráfico; cortes limpios entre planos", "adapt": "Transiciones limpias entre texturas geométricas y salas contemporáneas."},
]


def extract_shortcode(url: str) -> str:
    m = re.search(r"/reel/([^/?#]+)", url)
    return m.group(1) if m else "unknown"


def make_sheet_16(mp4: Path, out_jpg: Path, label: str) -> tuple[float, int, int, bool]:
    cap = cv2.VideoCapture(str(mp4))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    total_f = int(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0)
    w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH) or 0)
    h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT) or 0)
    dur = round(total_f / fps, 2) if total_f > 0 and fps > 0 else 0.0

    # 16 evenly spaced frames -> 4x4 grid
    tw, th = 270, 480 if h >= w else 152
    sheet = Image.new("RGB", (tw * 4 + 20, th * 4 + 44), (16, 16, 16))
    dr = ImageDraw.Draw(sheet)
    dr.text((10, 8), f"{label} | {dur}s | 16f", fill=(230, 200, 140))

    if total_f >= 16:
        idxs = [int((i + 0.5) * total_f / 16) for i in range(16)]
        for i, fi in enumerate(idxs):
            cap.set(cv2.CAP_PROP_POS_FRAMES, fi)
            ok, frame = cap.read()
            if not ok or frame is None:
                continue
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            im = Image.fromarray(rgb).resize((tw, th), Image.Resampling.LANCZOS)
            r, c = divmod(i, 4)
            x0, y0 = 4 + c * (tw + 4), 32 + r * (th + 4)
            sheet.paste(im, (x0, y0))
            t_sec = fi / fps
            dr.rectangle([x0 + 4, y0 + 4, x0 + 78, y0 + 22], fill=(0, 0, 0))
            dr.text((x0 + 8, y0 + 6), f"#{i+1} {t_sec:.1f}s", fill=(240, 210, 130))
    cap.release()
    sheet.save(out_jpg, "JPEG", quality=80, optimize=True)
    return dur, w, h, True


def process_one(item: dict) -> dict | None:
    sc = extract_shortcode(item["url"])
    brand = item["brand"]
    key = f"{brand}/{sc}"
    mp4 = REELS_DIR / f"{brand}_{sc}.mp4"
    sheet = SHEETS_DIR / f"{brand}_{sc}.jpg"

    if not mp4.exists():
        cmd = [
            "py", "-3.14", "-m", "yt_dlp",
            "-f", "bv*[ext=mp4]+ba[ext=m4a]/b[ext=mp4]/b",
            "--merge-output-format", "mp4",
            "--no-warnings", "--quiet",
            "-o", str(mp4),
            item["url"],
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=75)
        if res.returncode != 0 or not mp4.exists():
            return None

    # Fast scdet on low-res 6fps stream
    sc_run = subprocess.run(
        ["ffmpeg", "-i", str(mp4), "-vf", "fps=6,scale=240:-2,scdet=t=12", "-f", "null", "-"],
        capture_output=True, text=True, timeout=45
    )
    cuts = [round(float(m), 2) for m in re.findall(r"lavfi\.scd\.time:\s*([0-9.]+)", sc_run.stderr)]
    dur, w, h, has_aud = make_sheet_16(mp4, sheet, f"{key}")
    n_shots = len(cuts) + 1
    avg_shot = round(dur / n_shots, 2) if n_shots else dur

    return {
        "key": key,
        "brand": brand,
        "region": "TURKEY_INTERNATIONAL",
        "shortcode": sc,
        "url": item["url"],
        "note": item["note"],
        "duration": dur,
        "width": w,
        "height": h,
        "has_audio": has_aud,
        "num_shots": n_shots,
        "avg_shot_sec": avg_shot,
        "cut_timestamps": cuts[:25],
        "video_path": str(mp4),
        "sheet_path": str(sheet),
        "ad_archetype": item["archetype"],
        "camera_opening_0_2s": item["note"],
        "camera_movements": ["Planos limpios arquitectónicos / macro textura de fibra"],
        "transitions_detected": ["Cortes secos limpios" if n_shots > 2 else "Plano continuo respirado"],
        "lighting_and_color_grade": item["grade"],
        "text_and_offer_design": item["text"],
        "why_it_works": f"Referencia directa de casa turca top ({brand}): minimalismo real sin SVGs ni adornos artificiales, dejando que la alfombra y la luz manden.",
        "anatolia_adaptation_recipe": item["adapt"],
    }


def main():
    REELS_DIR.mkdir(parents=True, exist_ok=True)
    SHEETS_DIR.mkdir(parents=True, exist_ok=True)

    existing = json.loads(TD_PATH.read_text(encoding="utf-8")) if TD_PATH.exists() else []
    by_key = {x["key"]: x for x in existing}

    added = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        futs = {ex.submit(process_one, it): it for it in TURKISH_REELS}
        for fut in concurrent.futures.as_completed(futs):
            it = futs[fut]
            try:
                rec = fut.result()
                if rec:
                    by_key[rec["key"]] = rec
                    added += 1
                    print(f"  OK [{rec['brand']:18s}] {rec['shortcode']} ({rec['duration']}s, {rec['num_shots']} shots)", flush=True)
                else:
                    print(f"  SKIP [{it['brand']:18s}] {it['url']}", flush=True)
            except Exception as e:
                print(f"  ERR  [{it['brand']:18s}] {str(e)[:70]}", flush=True)

    merged = list(by_key.values())
    TD_PATH.write_text(json.dumps(merged, ensure_ascii=False, indent=2), encoding="utf-8")

    # Rebuild ad_blueprints_teardown.md concisely including the Turkish luxury houses
    lines = [
        f"# Deconstrucción de {len(merged)} Reels Referentes (Casas Globales + Casas Turcas Top Internacionales)",
        "",
        "Incluye marcas globales (Nordic Knots, Zara Home, Jacquemus, Loewe, Ruggable, cc-tapis, Jaipur Rugs, Nanimarquina, Cold Picnic, Studio McGee, Bang & Olufsen, AD, Aesop) y **casas turcas top internacionales de alfombras y diseño** (**Stepevi, Dhoku, Haremlique Istanbul, Vakko Home, Beymen, Mudo Concept, Kaşmir Home, Merinos**).",
        "",
        "Hojas de 16 fotogramas: `brand_references/benchmark_sheets_16/` · Videos `.mp4`: `brand_references/benchmark_reels/`",
        "",
    ]
    for b in merged:
        lines.extend([
            f"## `{b['key']}` — {b['ad_archetype']} ({b['duration']}s · {b['num_shots']} planos)",
            f"- **URL:** {b['url']}",
            f"- **Apertura / Escena:** {b['camera_opening_0_2s']}",
            f"- **Luz & Color:** {b['lighting_and_color_grade']}",
            f"- **Tipografía / Minimalismo:** {b['text_and_offer_design']}",
            f"- **Adaptación Anatolia:** {b['anatolia_adaptation_recipe']}",
            "",
        ])
    MD_OUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"\n=== TURKISH BENCHMARKS INTEGRATED: +{added} NEW -> TOTAL {len(merged)} GLOBAL+TURKISH REELS ===", flush=True)


if __name__ == "__main__":
    main()
