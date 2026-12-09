#!/usr/bin/env python3
"""
Builds the complete Anatolia Concept Agent Reference Pack:
  1. brand_references/brand_dna_master.json  (machine-readable design + social + offer tokens)
  2. brand_references/reference_board.html   (interactive visual moodboard using local .ttf fonts)
  3. agent_skill/anatolia-creative-director/ (reusable Antigravity SKILL.md + references/)
"""

import json
from pathlib import Path

BASE_DIR = Path(r"c:\Users\alios\Downloads\anatolia_video_factory")
REF_DIR = BASE_DIR / "brand_references"
FONTS_DIR = REF_DIR / "fonts"
SKILL_DIR = BASE_DIR / "agent_skill" / "anatolia-creative-director"
SKILL_REF_DIR = SKILL_DIR / "references"
SKILL_REF_DIR.mkdir(parents=True, exist_ok=True)

BRAND_DNA = {
    "meta": {
        "brand": "Anatolia Concept (Bolivia)",
        "generated_from": "Live CSS extraction (12 global sites) + Live Instagram analysis (9 profiles) + 32 downloaded OFL .ttf fonts",
        "fonts_dir": str(FONTS_DIR),
        "video_catalog_path": str(BASE_DIR / "analysis" / "catalog.json"),
    },
    "offer_typography_systems": [
        {
            "id": "jaipur_luxury_sale",
            "name": "Jaipur Rugs — Luxury Badge-Free SALE",
            "when_to_use": "Descuentos fuertes (30%–60% OFF, Black Friday, Navidad) SIN parecer flyer barato.",
            "rules": [
                "CERO cajas neón, CERO estrellas de explosión, CERO bordes redondeados gruesos.",
                "Fondo: video editorial cálido/oscuro con gradiente sutil negro 35% detrás del texto.",
                "Jerarquía centrada en 3 líneas: Micro-marca fina -> Titular gigante -> Subtítulo con separador |.",
            ],
            "fonts": {
                "eyebrow": {"file": "Jost-Light.ttf", "size_px": 28, "tracking": "0.28em", "case": "UPPERCASE", "color": "#FFFFFF"},
                "headline": {"file": "Jost-Bold.ttf", "size_px": 116, "tracking": "0.08em", "case": "UPPERCASE", "color": "#FFFFFF"},
                "subline": {"file": "Manrope-Bold.ttf", "size_px": 30, "tracking": "0.18em", "case": "UPPERCASE", "color": "#F6F4EF"},
            },
            "example_copy": {
                "eyebrow": "ANATOLIA CONCEPT",
                "headline": "SALE",
                "subline": "500+ ALFOMBRAS TURCAS  |  HASTA 50% OFF",
            },
            "palette": ["#0E0D0C", "#FFFFFF", "#F6F4EF", "#D4AF68"],
        },
        {
            "id": "ruggable_performance_stack",
            "name": "Ruggable — High-CTR Performance Stack",
            "when_to_use": "Anuncios de conversión directa en Reels/TikTok (lanzamientos, 2x1, promos con código, guías).",
            "rules": [
                "Combina serif cálida (deseo) + sans geométrica limpia (precio/oferta).",
                "Usa etiqueta rectangular limpia (`0px` o pill `999px` en terracota `#934B32` o carmesí `#B30000`) solo para la serie o el código.",
                "Subtítulos abajo centrados en `Manrope-SemiBold` blanco con sombra suave.",
            ],
            "fonts": {
                "eyebrow": {"file": "PlayfairDisplay-RegularItalic.ttf", "size_px": 46, "tracking": "0.02em", "case": "Title Case", "color": "#F6F4EF"},
                "kicker": {"file": "Manrope-ExtraBold.ttf", "size_px": 28, "tracking": "0.20em", "case": "UPPERCASE", "color": "#FFFFFF"},
                "headline": {"file": "PlayfairDisplay-Bold.ttf", "size_px": 92, "tracking": "-0.01em", "case": "UPPERCASE", "color": "#FFFFFF"},
                "badge_bg": "#934B32",
                "badge_text": "#FFFFFF",
            },
            "example_copy": {
                "eyebrow": "Presentando",
                "kicker": "FÁCIL LIMPIEZA · HIPOALERGÉNICA",
                "headline": "SEDA TURCA",
                "badge": "2+ ALFOMBRAS · 15% OFF",
            },
            "palette": ["#1A1817", "#F6F4EF", "#EBE8DD", "#934B32", "#657567", "#B30000"],
        },
        {
            "id": "zara_home_story_lockup",
            "name": "Zara Home — Editorial Story Lockup",
            "when_to_use": "Campañas de temporada (Navidad, Invierno), tours de sala/dormitorio, contenido aspiracional sin descuento.",
            "rules": [
                "Usa corchetes `[ Historia 01 ]` en monospace arriba para convertir tus videos en una serie coleccionable.",
                "Título en serif editorial limpia + ubicación en itálica entre paréntesis.",
                "Luz cálida, ritmo pausado (2.5–4s por plano), cero signos de exclamación.",
            ],
            "fonts": {
                "eyebrow": {"file": "SpaceMono-Regular.ttf", "size_px": 24, "tracking": "0.12em", "case": "Title Case", "color": "#F8F7F3"},
                "headline": {"file": "CormorantGaramond-SemiBold.ttf", "size_px": 84, "tracking": "0.02em", "case": "Title Case", "color": "#FFFFFF"},
                "subline": {"file": "CormorantGaramond-RegularItalic.ttf", "size_px": 40, "tracking": "0.04em", "case": "Title Case", "color": "#ECEAE2"},
            },
            "example_copy": {
                "eyebrow": "[ Historia 01 ]",
                "headline": "Navidad en Casa",
                "subline": "( Santa Cruz · Cochabamba · La Paz )",
            },
            "palette": ["#23221E", "#F8F7F3", "#ECEAE2", "#C2BCAC", "#656159"],
        },
        {
            "id": "nordic_knots_gold_whisper",
            "name": "Nordic Knots — Quiet Luxury Gold Serif",
            "when_to_use": "Lanzamiento de colección premium, Dark Luxury Mármol & Oro, arquitectura de ticket alto.",
            "rules": [
                "UNA sola palabra protagonista en serif itálica dorada (`#D4AF68`) sobre video limpio.",
                "Micro-marca en sans geométrica ultra-espaciada en borde superior o inferior.",
                "`border-radius: 0px` siempre. Cero texto extra durante el resto del video.",
            ],
            "fonts": {
                "eyebrow": {"file": "Jost-Regular.ttf", "size_px": 22, "tracking": "0.32em", "case": "UPPERCASE", "color": "#FCFAEE"},
                "headline": {"file": "CormorantGaramond-SemiBoldItalic.ttf", "size_px": 124, "tracking": "0.04em", "case": "UPPERCASE", "color": "#D4AF68"},
            },
            "example_copy": {
                "eyebrow": "ANATOLIA CONCEPT",
                "headline": "ESENCIA",
                "subline": "COLECCIÓN MÁRMOL & ORO",
            },
            "palette": ["#191817", "#FCFAEE", "#D4AF68", "#453820", "#5B2525", "#334F34"],
        },
        {
            "id": "cctapis_craft_documentary",
            "name": "cc-tapis + Nanimarquina — Arte, Color & Subtítulo Cine",
            "when_to_use": "Artesanía, lavado vintage, corte ovalado a medida, seda tejida a mano, manifiesto Anti-Beige.",
            "rules": [
                "Portada: tarjeta de color mate galería (`#8E0000` rojo, `#0D613E` esmeralda, `#453820` oliva) con `SpaceMono` + `Jost`.",
                "Durante el video: subtítulos estilo cine documental abajo en amarillo Loewe/cc-tapis (`#F2CA56`) con contorno negro fino.",
            ],
            "fonts": {
                "eyebrow": {"file": "SpaceMono-Bold.ttf", "size_px": 24, "tracking": "0.16em", "case": "UPPERCASE", "color": "#FFFFFF"},
                "headline": {"file": "Jost-SemiBold.ttf", "size_px": 72, "tracking": "0.06em", "case": "UPPERCASE", "color": "#FFFFFF"},
                "subtitle": {"file": "Inter-SemiBold.ttf", "size_px": 34, "tracking": "0.01em", "case": "Sentence case", "color": "#F2CA56"},
            },
            "example_copy": {
                "eyebrow": "CAPÍTULO 03 · OFICIO",
                "headline": "HECHO A MEDIDA",
                "subline": "\"Cada curva se corta y remalla a mano para tu espacio.\"",
            },
            "palette": ["#000000", "#8E0000", "#0D613E", "#F2CA56", "#FDEEE3", "#453820"],
        },
    ],
    "brands": [
        {
            "id": "nordic_knots",
            "name": "Nordic Knots",
            "country": "Suecia",
            "category": "Alfombras Élite",
            "real_fonts": ["NordicSans"],
            "free_ttf_match": ["Jost-Regular.ttf", "CormorantGaramond-SemiBoldItalic.ttf"],
            "palette": ["#FFFFFF", "#000000", "#F7F7F7", "#6A6A6A", "#5B2525", "#334F34", "#D4AF68"],
            "ui_tokens": {"border_radius": "0px", "button_case": "UPPERCASE", "offer_style": "Sin badges; usa 'NEW IN', 'GIFT SHOP', 'Schedule a free consultation'"},
            "social_handle": "@nordicknots (519K)",
            "what_to_steal": "Portadas de Reels con 1 palabra en serif itálica dorada ('GRACE') + micro-marca espaciada; recorridos 'Hanging With...' en casas reales; cero flyers.",
            "reference_urls": [
                {"url": "https://www.instagram.com/nordicknots/reel/DdZVgq3ubUX/", "why": "Portada 'GRACE' en serif itálica dorada sobre rojo profundo — molde exacto para lanzamientos premium."},
                {"url": "https://www.instagram.com/nordicknots/reel/DYxEpb7vJv9/", "why": "286K vistas: tour de casa real con tipografía sans finísima en márgenes."},
                {"url": "https://www.instagram.com/nordicknots/reel/Dfktv4PAP3O/", "why": "101K vistas: movimiento/danza sobre alfombra demostrando textura sin texto."},
                {"url": "https://www.instagram.com/nordicknots/reel/DaQUP_Tp4ya/", "why": "133K vistas: campaña surreal de cancha verde de tenis hecha con alfombra."},
            ],
        },
        {
            "id": "beni_rugs",
            "name": "Beni Rugs",
            "country": "Marruecos / EE.UU.",
            "category": "Alfombras Élite",
            "real_fonts": ["Arizona Flare", "Suisse Intl", "Inter"],
            "free_ttf_match": ["CormorantGaramond-Regular.ttf", "Inter-Regular.ttf", "Inter-Bold.ttf"],
            "palette": ["#F1EEE8", "#E7E1D5", "#453820", "#0A0A0A", "#8B0000", "#FFFFFF"],
            "ui_tokens": {"border_radius": "0px", "letter_spacing": "0.12em–0.14em", "offer_style": "'The Holiday Edit', 'Custom Sizing', 'Trade Program'"},
            "social_handle": "benirugs.com",
            "what_to_steal": "Paleta lana cruda (`#F1EEE8`) + bronce oliva (`#453820`) + serif editorial + botones rectos 0px; equilibrio perfecto entre oficio ancestral y casa moderna.",
            "reference_urls": [
                {"url": "https://www.benirugs.com", "why": "Sistema tipográfico Arizona Flare + Inter con botones 0px y paleta cálida natural."},
                {"url": "https://www.instagram.com/benirugs/p/BOzW7NShCp8/", "why": "Plano cenital limpio con luz de día mostrando densidad del tejido."},
            ],
        },
        {
            "id": "ruggable",
            "name": "Ruggable",
            "country": "EE.UU.",
            "category": "Conversión & Ofertas",
            "real_fonts": ["aprisRuggable", "Manrope"],
            "free_ttf_match": ["PlayfairDisplay-Bold.ttf", "PlayfairDisplay-RegularItalic.ttf", "Manrope-Bold.ttf", "Manrope-ExtraBold.ttf"],
            "palette": ["#1A1817", "#F6F4EF", "#EBE8DD", "#934B32", "#657567", "#B30000"],
            "ui_tokens": {"border_radius": "0px / pill 50px", "offer_style": "Buy 2+ Rugs Get 15% Off | Code BUY2GET15; portadas de serie en cajas limpias"},
            "social_handle": "@ruggable (1.7M)",
            "what_to_steal": "La mejor jerarquía tipográfica de ofertas y portadas de Reels del mundo: serif itálica + sans tracking + serif gigante; cajas sólidas de serie ('Hosting 101'); ganchos de vida real (bebés, limpieza, recibidores).",
            "reference_urls": [
                {"url": "https://www.instagram.com/ruggable/reel/DePGl2miE5v/", "why": "Portada 'Introducing EASY CARE WOOL' directamente sobre macro de textura — fórmula maestra."},
                {"url": "https://www.instagram.com/ruggable/reel/Df77QmFyPFc/", "why": "Gancho 'ENTRY UPGRADE (!)' con creadora sosteniendo alfombra enrollada."},
                {"url": "https://www.instagram.com/grossypelosi/reel/DgDLcHLizmv/", "why": "61K vistas: caja roja limpia de serie ('Hosting 101') súper replicable."},
                {"url": "https://www.instagram.com/ruggable/p/DgiQh_OmIbG/", "why": "Carrusel minimalista crema 'RUGGABLE UNROLLED / 2026' para tendencias."},
            ],
        },
        {
            "id": "cc_tapis",
            "name": "cc-tapis",
            "country": "Italia (Milán)",
            "category": "Arte & Anti-Beige",
            "real_fonts": ["Apercu Mono", "Neue Haas Unica", "Alte Haas Grotesk"],
            "free_ttf_match": ["SpaceMono-Regular.ttf", "Inter-SemiBold.ttf"],
            "palette": ["#000000", "#8E0000", "#0D613E", "#FDEEE3", "#EEC67F", "#F0F0F0"],
            "ui_tokens": {"border_radius": "2px–4px", "offer_style": "Cero descuentos; usa 'Request a quote', 'Explore all collections'"},
            "social_handle": "@cc_tapis (164K)",
            "what_to_steal": "Subtítulos amarillos estilo cine documental en procesos reales + clips crudos de procedencia (como una alfombra viajando en moto, 335K vistas) + color valiente.",
            "reference_urls": [
                {"url": "https://www.instagram.com/cc_tapis/reel/DRCghE3DHDt/", "why": "335K vistas: alfombra atada a una moto — demuestra que un plano crudo real gana a un comercial rígido."},
                {"url": "https://www.instagram.com/cc_tapis/reel/DYr0Xe2s693/", "why": "Subtítulos amarillos de cine documental sobre proceso creativo cenital."},
                {"url": "https://www.instagram.com/cc_tapis/p/DgiOFJ1ApDQ/", "why": "Interior milanés con alfombra mostaza geométrica y sillón negro escultórico."},
            ],
        },
        {
            "id": "jaipur_rugs",
            "name": "Jaipur Rugs",
            "country": "India",
            "category": "Patrimonio & SALE Lujo",
            "real_fonts": ["Geometric Sans + Condensed Display"],
            "free_ttf_match": ["Jost-Light.ttf", "Jost-Bold.ttf", "Oswald-Bold.ttf", "Manrope-Bold.ttf"],
            "palette": ["#1A1412", "#FFFFFF", "#D4AF68", "#8B1E24", "#23395B", "#F4EFE6"],
            "ui_tokens": {"border_radius": "0px", "offer_style": "SALE gigante blanco limpio sin cajas: 'JAIPUR RUGS / SALE / 10,000+ CARPETS | UPTO 60% OFF'"},
            "social_handle": "@jaipurrugs (241K)",
            "what_to_steal": "Cómo anunciar 50%–60% OFF SIN bajar el estatus de marca (texto blanco gigante limpio sin cajas neón sobre video real de calidad) + planos cenitales monumentales.",
            "reference_urls": [
                {"url": "https://www.instagram.com/jaipurrugs/reel/Dd04QKZTmGY/", "why": "Plantilla exacta de 'SALE | UPTO 60% OFF' elegante sin badges baratos."},
                {"url": "https://www.instagram.com/jaipurrugs/reel/Dgjoc6ntPDU/", "why": "Portada 'THE CRAFT EDIT' condensada + subtítulo dorado espaciado."},
                {"url": "https://www.instagram.com/jaipurrugs/reel/DfZDfqaP4-q/", "why": "70K vistas: plano cenital a la luz de velas sobre alfombras superpuestas."},
                {"url": "https://www.instagram.com/jaipurrugs/reel/DdWPHAEPrUD/", "why": "Alfombra monumental en exteriores naturales (contraste surreal)."},
            ],
        },
        {
            "id": "nanimarquina",
            "name": "Nanimarquina",
            "country": "España (Barcelona)",
            "category": "Autoridad Arquitectónica",
            "real_fonts": ["Jost", "Futura"],
            "free_ttf_match": ["Jost-Light.ttf", "Jost-Medium.ttf", "Jost-Bold.ttf"],
            "palette": ["#000000", "#FFFFFF", "#EEECEA", "#E4B497", "#156064", "#505050"],
            "ui_tokens": {"border_radius": "0px", "offer_style": "'Regala diseño', 'Envío gratuito', 'Edición limitada'"},
            "social_handle": "@nanimarquina_official (105K)",
            "what_to_steal": "Tarjetas de capítulo sobre bloques de color mate ('Chapter 1, 2, 3'), muestras de texturas sobre pisos reales y Reels lentos de proceso artesanal.",
            "reference_urls": [
                {"url": "https://www.instagram.com/nanimarquina_official/reel/DgQb4ELCglD/", "why": "Tipografía limpia sobre muestras de bloque de color anunciando nueva paleta."},
                {"url": "https://www.instagram.com/nanimarquina_official/reel/De1lL5nlc2d/", "why": "26K vistas: mini-documental silencioso de oficio artesanal."},
                {"url": "https://www.instagram.com/nanimarquina_official/p/DglCQ-vDufb/", "why": "Encuadre arquitectónico limpio y calmo en sala bañada de sol."},
            ],
        },
        {
            "id": "zara_home",
            "name": "Zara Home",
            "country": "España",
            "category": "Editorial & Temporada",
            "real_fonts": ["Editorial Serif + Bracketed Mono + Script"],
            "free_ttf_match": ["CormorantGaramond-SemiBold.ttf", "CormorantGaramond-RegularItalic.ttf", "SpaceMono-Regular.ttf"],
            "palette": ["#23221E", "#F8F7F3", "#ECEAE2", "#8C6D53", "#4A3B32"],
            "ui_tokens": {"border_radius": "0px", "offer_style": "Narrativa de temporada: '[ Story 11 ]', 'Christmas at...', 'Gift Ideas'"},
            "social_handle": "@zarahome (8.1M)",
            "what_to_steal": "Sistema de títulos `[ Story 11 ] / Título / ( Ciudad )`, luz cálida cinematográfica, rituales de diciembre y props inesperados que modernizan alfombras clásicas.",
            "reference_urls": [
                {"url": "https://www.instagram.com/zarahome/reel/DgcW6IKoMmO/", "why": "Lockup tipográfico `[ Story 11 ]` + serif + itálica centrado sobre video cálido."},
                {"url": "https://www.instagram.com/zarahome/p/DgrogINitim/", "why": "Cómo un objeto moderno (guitarra/mesa cubo) rejuvenece una alfombra crema clásica."},
                {"url": "https://www.instagram.com/zarahome/p/DgHgMxTjZV3/", "why": "Referencia maestra de sala navideña elegante con velas (cero cliché barato)."},
            ],
        },
        {
            "id": "jacquemus",
            "name": "Jacquemus",
            "country": "Francia",
            "category": "Surrealismo Outdoor",
            "real_fonts": ["Clean Geometric Sans (Zero overlay on grid)"],
            "free_ttf_match": ["Jost-Medium.ttf", "Inter-Medium.ttf"],
            "palette": ["#FFFFFF", "#000000", "#D4A853", "#8E4B32", "#556B2F", "#87CEEB"],
            "ui_tokens": {"border_radius": "0px", "offer_style": "Cero texto sobre imagen; diario de fechas ('8 de diciembre') y ganchos cómicos 2s"},
            "social_handle": "@jacquemus (6.8M)",
            "what_to_steal": "Contraste exterior poético (encaja 100% con tus clips en playa de piedras, escalinatas palaciegas y parque) + comedia seca de 2 segundos.",
            "reference_urls": [
                {"url": "https://www.instagram.com/jacquemus/p/DgsK8PVoIxZ/", "why": "Diario visual minimalista de diciembre con solo la fecha como caption."},
                {"url": "https://www.instagram.com/jacquemus/reel/Ddoo-a8o2WM/", "why": "2.1M vistas: gancho humorístico de 2 segundos + producto escultórico."},
            ],
        },
        {
            "id": "loewe",
            "name": "Loewe",
            "country": "España",
            "category": "Artesanía + Humor TikTok",
            "real_fonts": ["Loewe", "Avus", "Poppins"],
            "free_ttf_match": ["CormorantGaramond-Bold.ttf", "Inter-SemiBold.ttf"],
            "palette": ["#000000", "#F8F8F8", "#F2CA56", "#D87D41", "#AE3433", "#56923B"],
            "ui_tokens": {"border_radius": "10px", "offer_style": "'The gift of craft' — lujo artesanal mezclado con humor y color audaz"},
            "social_handle": "@loewe (6.8M)",
            "what_to_steal": "Sello tipográfico grande en amarillo azafrán (`#F2CA56`) en una esquina sobre bodegón limpio + macro hipnótico de textura suave + permiso para humor inteligente.",
            "reference_urls": [
                {"url": "https://www.instagram.com/loewe/p/Dgct6B2iE0P/", "why": "Marca serif amarilla en esquina superior derecha sobre composición surreal."},
                {"url": "https://www.instagram.com/loewe/reel/DgNRNSkIJjl/", "why": "2.9M vistas: macro de caída y suavidad de material — traducible directo a fibras y flecos."},
            ],
        },
        {
            "id": "bang_olufsen",
            "name": "Bang & Olufsen",
            "country": "Dinamarca",
            "category": "Dark Luxury & ASMR",
            "real_fonts": ["BeoSupreme", "BeoLogue", "Lexend Deca"],
            "free_ttf_match": ["Jost-Medium.ttf", "CormorantGaramond-BoldItalic.ttf"],
            "palette": ["#191817", "#FCFAEE", "#555555", "#ACA69F", "#BF2839"],
            "ui_tokens": {"border_radius": "0px / 24px", "letter_spacing": "1px–2px", "offer_style": "'Find the perfect gift', 'Some moments call for something extraordinary.'"},
            "social_handle": "bang-olufsen.com",
            "what_to_steal": "Paleta obsidiana (`#191817`) + marfil champagne (`#FCFAEE`), macros lentos de textura y diseño sonoro ASMR que hace sentir el producto a través de la pantalla.",
            "reference_urls": [
                {"url": "https://www.bang-olufsen.com/en/us", "why": "Referencia definitiva de Dark Luxury, espaciado amplio y tono solemne."},
            ],
        },
        {
            "id": "studio_mcgee",
            "name": "McGee & Co.",
            "country": "EE.UU.",
            "category": "Interiores Cálidos & Urgencia Elegante",
            "real_fonts": ["Sainte Colombe", "Instrument Sans", "Neue Haas"],
            "free_ttf_match": ["CormorantGaramond-Regular.ttf", "InstrumentSans-Regular.ttf", "InstrumentSans-SemiBold.ttf"],
            "palette": ["#FFFFFF", "#F8F7F3", "#ECEAE2", "#C2BCAC", "#2C2C2C", "#CA462A"],
            "ui_tokens": {"border_radius": "2px–3px", "offer_style": "Urgencia elegante sin gritar: '2 Days Left To Get In-Stock by Christmas'"},
            "social_handle": "mcgeeandco.com",
            "what_to_steal": "Cómo comunicar urgencia real de stock en diciembre ('Últimos días para entrega antes de Navidad') usando serif fina + Instrument Sans en paleta marfil/piedra/terracota.",
            "reference_urls": [
                {"url": "https://www.mcgeeandco.com", "why": "Paleta cálida exacta (`#F8F7F3`, `#ECEAE2`, `#2C2C2C`, `#CA462A`) y copy de urgencia limpia."},
            ],
        },
    ],
}

# 1) Write brand_dna_master.json + skill reference copy
master_path = REF_DIR / "brand_dna_master.json"
master_path.write_text(json.dumps(BRAND_DNA, ensure_ascii=False, indent=2), encoding="utf-8")
(SKILL_REF_DIR / "brand_tokens.json").write_text(json.dumps(BRAND_DNA, ensure_ascii=False, indent=2), encoding="utf-8")

# 2) Write SKILL.md for future agents
SKILL_MD = """---
name: anatolia-creative-director
description: Creative Direction, Visual Style Rotation, Offer Typography, and Video Production Skill for Anatolia Concept (Bolivia). Load this skill whenever generating ad concepts, video scripts, Reels/TikTok edits, offer graphics, or creative campaigns for Anatolia Concept so agents NEVER repeat the same style, strictly enforce the people/no-people policy per source account, and apply world-class luxury rug & home-design aesthetics.
---

# Anatolia Concept — Creative Director & Brand Reference Skill

## Non-Negotiable Rules (Read First!)

1. **ANTI-REPETITION MANDATE:** Never produce two consecutive videos/ads in the same visual style, color palette, or typography system. Rotate deliberately across the 5 Typography/Offer Systems and 8–10 Visual Styles defined below.
2. **STRICT PEOPLE POLICY (ZERO EXCEPTIONS):**
   - **PEOPLE ALLOWED (`people_allowed: true`):** `fb_anatoliabolivia`, `fb_AnatoliaconceptSC`, `fb_anatoliaconcept_lp`, `tt_anatoliaconcept_s`, `tt_anatolia_concept_cbba` (and Anatolia Bolivia IG mirrors).
   - **NO PEOPLE ALLOWED (`people_allowed: false`):** `ig_casalfombras`, `ig_alfombras_turcas`, `ig_mundo_de_alfombras`. You may ONLY use segments explicitly marked `has_people: false` (`USABLE_CLEAN_NO_PEOPLE` or clean spans of `USABLE_TRIM_ONLY_NO_PEOPLE`). Never use `BLOCKED_HAS_PEOPLE` files.
3. **BAN CHEAP FLYERS:** Never use neon yellow/red starbursts, thick black drop shadows, Comic/impact clutter, or giant "50% OFF!!" stickers covering the rug. Even during a 50%–60% SALE, use the **Jaipur Rugs Luxury Sale** or **Ruggable Performance Stack** typography systems below.
4. **USE VERIFIED ASSETS FIRST:** Always pull video clips from `c:\\Users\\alios\\Downloads\\anatolia_video_factory\\analysis\\catalog.json` (330 unique frame-analyzed videos) and render with `c:\\Users\\alios\\Downloads\\anatolia_video_factory\\scripts\\clip_cutter.py` (which enforces the people policy automatically).
5. **USE REAL INSTALLED `.TTF` FONTS:** All 32 commercial-free benchmark `.ttf` fonts are pre-downloaded at `c:\\Users\\alios\\Downloads\\anatolia_video_factory\\brand_references\\fonts\\`. Reference them directly in FFmpeg `drawtext`, Pillow, HTML/CSS, or video editors.

---

## The 5 Benchmark Offer & Typography Systems

Read `references/offer_typography_recipes.md` for full pixel/FFmpeg specs, or pick the right system by campaign goal:

| Goal | Reference Brand System | Display Font (`.ttf`) | Secondary / Offer Font (`.ttf`) | Signature Palette |
| :--- | :--- | :--- | :--- | :--- |
| **Descuentos 30–60% sin perder lujo** | **Jaipur Rugs SALE** | `Jost-Bold.ttf` (gigante, sin caja) | `Jost-Light.ttf` + `Manrope-Bold.ttf` (`\|` sep) | `#0E0D0C`, `#FFFFFF`, `#F6F4EF` |
| **Conversión directa / 2x1 / Códigos** | **Ruggable Stack** | `PlayfairDisplay-Bold.ttf` + `Italic` | `Manrope-ExtraBold.ttf` + badge `#934B32` | `#1A1817`, `#F6F4EF`, `#934B32`, `#657567` |
| **Campañas Temporada / Navidad / Salas** | **Zara Home `[ Story ]`** | `CormorantGaramond-SemiBold.ttf` | `SpaceMono-Regular.ttf` (`[ Historia 01 ]`) | `#23221E`, `#F8F7F3`, `#ECEAE2`, `#C2BCAC` |
| **Ticket Alto / Dark Luxury Mármol & Oro** | **Nordic Knots + RH + B&O** | `CormorantGaramond-SemiBoldItalic.ttf` | `Jost-Regular.ttf` (`+0.30em` tracking) | `#191817`, `#FCFAEE`, `#D4AF68`, `#453820` |
| **Artesanía / Anti-Beige / Corte a Medida** | **cc-tapis + Nanimarquina + Loewe** | `Jost-SemiBold.ttf` + `SpaceMono-Bold.ttf` | `Inter-SemiBold.ttf` (subtítulo `#F2CA56`) | `#000000`, `#8E0000`, `#0D613E`, `#F2CA56` |

---

## Creative DNA Formula for Anatolia Concept

Balance every weekly content batch using this global benchmark chemistry:
- **30% Zara Home + Nordic Knots + McGee & Co.** — Warm architectural rooms, seasonal campaigns, quiet urgency ("Últimos días antes de Navidad").
- **25% Ruggable** — Problem/solution Reels that convert (babies, cleaning, before/after, dining size rule, white vs warm light test).
- **20% Beni Rugs + Jaipur Rugs + cc-tapis + Nanimarquina** — Anti-beige bold rugs (Kazak, Tabriz, Kilim, silk), bespoke oval cutting/edging, vintage steam-wash craft.
- **15% Jacquemus + Loewe** — Surreal outdoor pattern-interrupts (stone beach, palace stairs, park + tea) + smart Bolivia store humor (only FB/TT Bolivia footage).
- **10% Aesop + Bang & Olufsen** — Dark Luxury marble/gold & voice-free tactile ASMR unrolling/macro reels.

---

## Reference Files in This Skill

- `references/brand_tokens.json` — Complete machine-readable JSON of all 11 extracted global brand palettes, fonts, UI radii, offer phrasing, and Instagram URLs.
- `references/offer_typography_recipes.md` — Exact layout, hierarchy, safe margins (9:16 Reels/TikTok), and ready-to-use FFmpeg `drawtext` styling recipes for all 5 offer systems.
- `references/social_benchmarks.md` — Verified live Instagram post & Reel benchmark URLs with hook/framing teardowns.

## Workspace Asset Locations

- **Video Catalog (330 unique videos):** `c:\\Users\\alios\\Downloads\\anatolia_video_factory\\analysis\\catalog.json`
- **Visual Video Gallery:** `c:\\Users\\alios\\Downloads\\anatolia_video_factory\\gallery.html`
- **Brand Moodboard:** `c:\\Users\\alios\\Downloads\\anatolia_video_factory\\brand_references\\reference_board.html`
- **Ready-to-Use `.ttf` Fonts (32 files):** `c:\\Users\\alios\\Downloads\\anatolia_video_factory\\brand_references\\fonts\\`
- **Automated Scripts:** `c:\\Users\\alios\\Downloads\\anatolia_video_factory\\scripts\\` (`bulk_downloader.py`, `extract_frames.py`, `analyze_workflow.py`, `clip_cutter.py`, `brand_dna_extractor.py`)
"""
pass  # SKILL.md v6 se edita a mano en agent_skill/anatolia-creative-director/ (no regenerar: volvía a la plantilla "libertad total")

# 3) Write references/offer_typography_recipes.md
OFFER_MD_LINES = [
    "# Offer & Cover Typography Recipes (9:16 Reels / TikTok / Meta Ads)",
    "",
    "All `.ttf` fonts are pre-installed in `c:\\Users\\alios\\Downloads\\anatolia_video_factory\\brand_references\\fonts\\`.",
    "",
    "## Safe Zones for 9:16 (1080x1920)",
    "- **Top safe margin:** `y >= 240px` (avoids status bar & Reels top UI)",
    "- **Bottom safe margin:** `y <= 1520px` (avoids captions, username & CTA buttons)",
    "- **Right safe margin:** `x <= 920px` (avoids like/comment/share icons)",
    "- **Contrast protection:** Always place a soft `linear-gradient` vignette (30–45% black) behind white text on bright rugs — NEVER harsh opaque boxes unless intentionally using the Ruggable Series Card style.",
    "",
]
for sys_obj in BRAND_DNA["offer_typography_systems"]:
    OFFER_MD_LINES.append(f"## {sys_obj['name']} (`{sys_obj['id']}`)")
    OFFER_MD_LINES.append(f"- **Cuándo usarlo:** {sys_obj['when_to_use']}")
    OFFER_MD_LINES.append(f"- **Paleta HEX:** `{', '.join(sys_obj['palette'])}`")
    OFFER_MD_LINES.append("- **Reglas clave:**")
    for r in sys_obj["rules"]:
        OFFER_MD_LINES.append(f"  - {r}")
    OFFER_MD_LINES.append("- **Tipografía exacta (`.ttf`):**")
    for k, v in sys_obj["fonts"].items():
        if isinstance(v, dict):
            OFFER_MD_LINES.append(f"  - `{k}`: `{v['file']}` | `{v['size_px']}px` | tracking `{v['tracking']}` | `{v['case']}` | `{v['color']}`")
        else:
            OFFER_MD_LINES.append(f"  - `{k}`: `{v}`")
    OFFER_MD_LINES.append(f"- **Ejemplo de copy listo:** `{json.dumps(sys_obj['example_copy'], ensure_ascii=False)}`")
    OFFER_MD_LINES.append("")

(SKILL_REF_DIR / "offer_typography_recipes.md").write_text("\n".join(OFFER_MD_LINES), encoding="utf-8")

# 4) Write references/social_benchmarks.md
SOC_LINES = [
    "# Verified Live Social & Web Benchmarks (11 Global Brands)",
    "",
    "Every URL below was verified live for creative agents to inspect framing, pacing, typography, and hooks.",
    "",
]
for b in BRAND_DNA["brands"]:
    SOC_LINES.append(f"## {b['name']} ({b['country']}) — {b['category']}")
    SOC_LINES.append(f"- **Handle / Web:** `{b['social_handle']}`")
    SOC_LINES.append(f"- **Fuentes reales detectadas:** `{', '.join(b['real_fonts'])}` -> **Equivalentes `.ttf` listos:** `{', '.join(b['free_ttf_match'])}`")
    SOC_LINES.append(f"- **Paleta HEX:** `{', '.join(b['palette'])}`")
    SOC_LINES.append(f"- **Qué aplicar en Anatolia:** {b['what_to_steal']}")
    SOC_LINES.append("- **Publicaciones / Reels de referencia:**")
    for u in b["reference_urls"]:
        SOC_LINES.append(f"  - {u['url']} — {u['why']}")
    SOC_LINES.append("")

(SKILL_REF_DIR / "social_benchmarks.md").write_text("\n".join(SOC_LINES), encoding="utf-8")

# 5) Build Interactive HTML Reference Board with REAL local @font-face rendering!
FONT_FACE_CSS = []
for f in sorted(FONTS_DIR.glob("*.ttf")):
    stem = f.stem
    FONT_FACE_CSS.append(
        f"@font-face {{ font-family: '{stem}'; src: url('fonts/{f.name}') format('truetype'); font-display: swap; }}"
    )

BRANDS_JSON = json.dumps(BRAND_DNA["brands"], ensure_ascii=False)
OFFERS_JSON = json.dumps(BRAND_DNA["offer_typography_systems"], ensure_ascii=False)

BOARD_HTML = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8" />
<title>Anatolia Concept — Brand DNA, Fuentes y Referencias Mundiales</title>
<style>
  {"".join(FONT_FACE_CSS)}
  :root {{ --bg:#0d0e12; --card:#161820; --border:#272a36; --text:#eef0f6; --muted:#9aa0b4; --gold:#d4af68; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; font-family:'Inter-Regular',system-ui,sans-serif; background:var(--bg); color:var(--text); padding:26px; max-width:1460px; margin-inline:auto; }}
  h1 {{ font-family:'CormorantGaramond-SemiBold',serif; font-size:40px; margin:0 0 6px; color:var(--gold); font-weight:600; }}
  h2 {{ font-family:'Jost-Medium',sans-serif; font-size:20px; letter-spacing:0.12em; text-transform:uppercase; color:#fff; margin:34px 0 14px; border-bottom:1px solid var(--border); padding-bottom:8px; }}
  .sub {{ color:var(--muted); font-size:14px; margin-bottom:22px; }}
  .offer-grid {{ display:grid; grid-template-columns:repeat(auto-fit, minmax(260px, 1fr)); gap:16px; }}
  .offer-card {{ border-radius:12px; overflow:hidden; border:1px solid var(--border); background:var(--card); display:flex; flex-direction:column; }}
  .offer-preview {{ height:260px; padding:22px; display:flex; flex-direction:column; justify-content:center; align-items:center; text-align:center; position:relative; }}
  .offer-meta {{ padding:14px; font-size:12.5px; color:#cbd5e1; display:flex; flex-direction:column; gap:6px; }}
  .brand-grid {{ display:grid; grid-template-columns:repeat(auto-fill, minmax(380px, 1fr)); gap:16px; }}
  .bcard {{ background:var(--card); border:1px solid var(--border); border-radius:12px; padding:16px; display:flex; flex-direction:column; gap:10px; }}
  .bhead {{ display:flex; justify-content:space-between; align-items:baseline; gap:8px; }}
  .bname {{ font-family:'Jost-SemiBold',sans-serif; font-size:19px; color:#fff; }}
  .bcat {{ font-size:11px; padding:3px 8px; border-radius:999px; background:#242736; color:var(--gold); text-transform:uppercase; letter-spacing:0.08em; }}
  .swatches {{ display:flex; gap:6px; flex-wrap:wrap; }}
  .sw {{ width:32px; height:32px; border-radius:6px; border:1px solid rgba(255,255,255,.18); position:relative; cursor:pointer; }}
  .sw:hover::after {{ content:attr(data-hex); position:absolute; bottom:36px; left:50%; transform:translateX(-50%); background:#000; color:#fff; padding:2px 6px; font-size:10px; border-radius:4px; white-space:nowrap; }}
  .tag {{ font-family:'SpaceMono-Regular',monospace; font-size:11px; color:#a5b4fc; background:#12131a; padding:3px 7px; border-radius:6px; display:inline-block; margin:2px 4px 2px 0; }}
  .links a {{ display:block; color:var(--gold); text-decoration:none; font-size:12px; margin-top:4px; line-height:1.35; }}
  .links a:hover {{ text-decoration:underline; }}
  .font-list {{ display:grid; grid-template-columns:repeat(auto-fill, minmax(290px, 1fr)); gap:12px; }}
  .fcard {{ background:var(--card); border:1px solid var(--border); border-radius:10px; padding:14px; }}
  .fsample {{ font-size:26px; margin-top:6px; color:#fff; }}
  .fname {{ font-family:'SpaceMono-Regular',monospace; font-size:11px; color:var(--muted); }}
</style>
</head>
<body>
  <h1>Anatolia Concept — Brand DNA &amp; Referencias Globales</h1>
  <div class="sub">Extraído en vivo de 11 marcas élite mundiales &middot; 32 fuentes <code>.ttf</code> listas en <code>brand_references/fonts/</code> &middot; Skill reutilizable en <code>agent_skill/anatolia-creative-director/</code></div>

  <h2>1. Los 5 Sistemas Maestros de Tipografía para Ofertas y Portadas (Preview en Vivo)</h2>
  <div class="offer-grid">
    <div class="offer-card">
      <div class="offer-preview" style="background:radial-gradient(circle at 50% 40%, #3a231b, #0e0d0c 85%);">
        <div style="font-family:'Jost-Light'; font-size:12px; letter-spacing:0.28em; color:#fff;">ANATOLIA CONCEPT</div>
        <div style="font-family:'Jost-Bold'; font-size:62px; letter-spacing:0.08em; color:#fff; line-height:1.05; margin:6px 0;">SALE</div>
        <div style="font-family:'Manrope-Bold'; font-size:11.5px; letter-spacing:0.16em; color:#f6f4ef;">500+ ALFOMBRAS TURCAS &nbsp;|&nbsp; HASTA 50% OFF</div>
      </div>
      <div class="offer-meta">
        <b>1. Jaipur Rugs — Luxury Badge-Free SALE</b>
        <span>Descuentos fuertes sin parecer flyer barato. Cero cajas neón.</span>
        <div><span class="tag">Jost-Light</span><span class="tag">Jost-Bold</span><span class="tag">Manrope-Bold</span></div>
      </div>
    </div>

    <div class="offer-card">
      <div class="offer-preview" style="background:linear-gradient(155deg, #2a241f, #1a1817);">
        <div style="font-family:'PlayfairDisplay-RegularItalic'; font-size:24px; color:#f6f4ef;">Presentando</div>
        <div style="font-family:'Manrope-ExtraBold'; font-size:11px; letter-spacing:0.22em; color:#ebe8dd; margin:4px 0 2px;">FÁCIL LIMPIEZA · HIPOALERGÉNICA</div>
        <div style="font-family:'PlayfairDisplay-Bold'; font-size:44px; color:#fff; line-height:1;">SEDA TURCA</div>
        <div style="margin-top:14px; background:#934b32; color:#fff; font-family:'Manrope-Bold'; font-size:11px; letter-spacing:0.12em; padding:6px 14px;">2+ ALFOMBRAS · 15% OFF</div>
      </div>
      <div class="offer-meta">
        <b>2. Ruggable — High-CTR Performance Stack</b>
        <span>Ideal para pauta y Reels que venden (lanzamientos, 2x1, códigos).</span>
        <div><span class="tag">PlayfairDisplay-Bold</span><span class="tag">Manrope-ExtraBold</span></div>
      </div>
    </div>

    <div class="offer-card">
      <div class="offer-preview" style="background:linear-gradient(160deg, #4b3d33, #23221e);">
        <div style="font-family:'SpaceMono-Regular'; font-size:12px; letter-spacing:0.14em; color:#eceae2;">[ Historia 01 ]</div>
        <div style="font-family:'CormorantGaramond-SemiBold'; font-size:44px; color:#fff; margin:8px 0 4px;">Navidad en Casa</div>
        <div style="font-family:'CormorantGaramond-RegularItalic'; font-size:19px; color:#eceae2;">( Santa Cruz · Cochabamba · La Paz )</div>
      </div>
      <div class="offer-meta">
        <b>3. Zara Home — Editorial Story Lockup</b>
        <span>Campañas de temporada, tours de salas y series coleccionables.</span>
        <div><span class="tag">SpaceMono-Regular</span><span class="tag">CormorantGaramond</span></div>
      </div>
    </div>

    <div class="offer-card">
      <div class="offer-preview" style="background:radial-gradient(circle at 50% 45%, #2b241d, #121110 85%);">
        <div style="font-family:'Jost-Regular'; font-size:10px; letter-spacing:0.32em; color:#fcfaee; position:absolute; top:20px;">ANATOLIA CONCEPT</div>
        <div style="font-family:'CormorantGaramond-SemiBoldItalic'; font-size:60px; letter-spacing:0.04em; color:#d4af68;">ESENCIA</div>
        <div style="font-family:'Jost-Light'; font-size:10px; letter-spacing:0.24em; color:#aca69f; margin-top:8px;">COLECCIÓN MÁRMOL &amp; ORO</div>
      </div>
      <div class="offer-meta">
        <b>4. Nordic Knots + B&amp;O — Quiet Luxury Gold</b>
        <span>Dark Luxury ticket alto. 1 sola palabra en serif itálica dorada.</span>
        <div><span class="tag">CormorantGaramond-SemiBoldItalic</span><span class="tag">Jost-Regular</span></div>
      </div>
    </div>

    <div class="offer-card">
      <div class="offer-preview" style="background:#8e0000;">
        <div style="font-family:'SpaceMono-Bold'; font-size:11px; letter-spacing:0.16em; color:#fdeee3;">CAPÍTULO 03 · OFICIO</div>
        <div style="font-family:'Jost-SemiBold'; font-size:36px; letter-spacing:0.06em; color:#fff; margin:10px 0;">HECHO A MEDIDA</div>
        <div style="font-family:'Inter-SemiBold'; font-size:13px; color:#f2ca56; margin-top:14px;">“Cada curva se corta y remalla a mano.”</div>
      </div>
      <div class="offer-meta">
        <b>5. cc-tapis + Nanimarquina — Arte &amp; Cine</b>
        <span>Manifiesto Anti-Beige, oficio real y subtítulos amarillos de cine.</span>
        <div><span class="tag">SpaceMono-Bold</span><span class="tag">Jost-SemiBold</span><span class="tag">Inter-SemiBold</span></div>
      </div>
    </div>
  </div>

  <h2>2. Las 11 Marcas Mundiales Analizadas (Paletas HEX, Fuentes y Links Reales)</h2>
  <div class="brand-grid" id="brands"></div>

  <h2>3. Catálogo de Fuentes .TTF Descargadas Listas Para Tus Agentes</h2>
  <div class="font-list" id="fonts"></div>

<script>
const BRANDS = {BRANDS_JSON};
document.getElementById('brands').innerHTML = BRANDS.map(b => `
  <div class="bcard">
    <div class="bhead">
      <div class="bname">${{b.name}} <span style="font-size:12px;color:#9aa0b4;font-weight:400;">(${{b.country}})</span></div>
      <span class="bcat">${{b.category}}</span>
    </div>
    <div style="font-size:12px;color:#9aa0b4;">${{b.social_handle}} &middot; <b>Fuentes web:</b> ${{b.real_fonts.join(', ')}}</div>
    <div class="swatches">${{b.palette.map(h => `<div class="sw" style="background:${{h}}" data-hex="${{h}}" title="${{h}}"></div>`).join('')}}</div>
    <div>${{b.free_ttf_match.map(f => `<span class="tag">${{f}}</span>`).join('')}}</div>
    <div style="font-size:13px;line-height:1.45;color:#dce1ee;"><b>Qué robarle:</b> ${{b.what_to_steal}}</div>
    <div style="font-size:12px;color:#9aa0b4;"><b>UI / Ofertas:</b> ${{b.ui_tokens.offer_style}}</div>
    <div class="links">
      ${{b.reference_urls.map(u => `<a href="${{u.url}}" target="_blank">&rarr; ${{u.why}}</a>`).join('')}}
    </div>
  </div>
`).join('');

const SHOW_FONTS = [
  ['CormorantGaramond-SemiBoldItalic', 'Esencia Turca · Lujo Silencioso'],
  ['CormorantGaramond-SemiBold', 'Navidad en Casa · Anatolia'],
  ['PlayfairDisplay-Bold', 'SEDA TURCA · 50% OFF'],
  ['PlayfairDisplay-RegularItalic', 'Presentando la nueva colección'],
  ['Manrope-ExtraBold', '2+ ALFOMBRAS · 15% OFF'],
  ['Jost-Bold', 'ANATOLIA SALE · 500+ PIEZAS'],
  ['Jost-Light', 'COCHABAMBA · SANTA CRUZ · LA PAZ'],
  ['InstrumentSans-SemiBold', 'Últimos días antes de Navidad'],
  ['SpaceMono-Regular', '[ Historia 01 ] · 100% Algodón'],
  ['Oswald-Bold', 'BASTA DE SALAS ABURRIDAS'],
];
document.getElementById('fonts').innerHTML = SHOW_FONTS.map(([f, txt]) => `
  <div class="fcard">
    <div class="fname">${{f}}.ttf</div>
    <div class="fsample" style="font-family:'${{f}}',sans-serif;">${{txt}}</div>
  </div>
`).join('');
</script>
</body>
</html>
"""
(REF_DIR / "reference_board.html").write_text(BOARD_HTML, encoding="utf-8")

print("=== BUILT COMPLETE BRAND REFERENCE PACK & AGENT SKILL ===")
print("  Master JSON:", master_path)
print("  Visual Board:", REF_DIR / "reference_board.html")
print("  Agent Skill:", SKILL_DIR / "SKILL.md")
print("  Skill Refs:", list(p.name for p in SKILL_REF_DIR.glob("*")))
