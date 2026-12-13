#!/usr/bin/env python3
r"""
Enriches EVERY video in Anatolia Concept's catalog (621 unique / 807 total) with a rich,
structured, agent-ready description & complete context dossier for Opus 5.5 agents:

Combines:
  1. Vision-analyzed `summary_es`, `usable_segments`, `rug_styles`, `dominant_colors`,
     `camera_motion`, `visual_quality`, `hook_potential`, `burned_in_text`, `policy_status`
  2. Original social media `.info.json` metadata (original post caption, title, upload date,
     view_count, like_count, comment_count, webpage_url)
  3. `scdet`-verified unbroken single-take long shots (`unbroken_long_shots.json`)
  4. Creative Director editorial tagging for Opus 5.5 Cross-Video Remix, Offers & Voiceover:
     - `remix_roles`, `campaign_uses`, `topic_tags`, `voiceover_fit`, `offer_overlay_safe`
     - `recommended_playlists`, `recommended_grade`, `slowmo_allowed`, `branch_city`
     - `agent_description` (complete rich narrative dossier in Spanish)

Outputs:
  - Updates `analysis/catalog.json` in place (100% backwards-compatible)
  - Writes `analysis/video_descriptions_master.json` (621 unique rich dossiers)
  - Writes `analysis/video_descriptions_by_account/<account>.md` (12 readable Markdown dossiers)
  - Writes `agent_skill/anatolia-creative-director/references/video_descriptions_index.md`
"""

import collections
import json
import re
from pathlib import Path

BASE = Path(r"c:\Users\alios\Downloads\anatolia_video_factory")
CATALOG_PATH = BASE / "analysis" / "catalog.json"
LONGSHOTS_PATH = BASE / "analysis" / "unbroken_long_shots.json"
RAW_DIR = BASE / "raw"
OUT_MASTER = BASE / "analysis" / "video_descriptions_master.json"
OUT_BY_ACC = BASE / "analysis" / "video_descriptions_by_account"
SKILL_REF_INDEX = BASE / "agent_skill" / "anatolia-creative-director" / "references" / "video_descriptions_index.md"

ACCOUNT_META = {
    "fb_anatoliabolivia": {"city": "Cochabamba / Bolivia", "origin": "Anatolia Concept Bolivia (Facebook)", "people_rule": "PERSONAS PERMITIDAS (cuenta oficial Bolivia)"},
    "fb_AnatoliaconceptSC": {"city": "Santa Cruz, Bolivia", "origin": "Anatolia Concept Santa Cruz (Facebook)", "people_rule": "PERSONAS PERMITIDAS (cuenta oficial Bolivia)"},
    "fb_anatoliaconcept_lp": {"city": "La Paz, Bolivia", "origin": "Anatolia Concept La Paz (Facebook)", "people_rule": "PERSONAS PERMITIDAS (cuenta oficial Bolivia)"},
    "tt_anatoliaconcept_s": {"city": "Santa Cruz, Bolivia", "origin": "Anatolia Concept Santa Cruz (TikTok)", "people_rule": "PERSONAS PERMITIDAS (cuenta oficial Bolivia)"},
    "tt_anatolia_concept_cbba": {"city": "Cochabamba, Bolivia", "origin": "Anatolia Concept Cochabamba (TikTok)", "people_rule": "PERSONAS PERMITIDAS (cuenta oficial Bolivia)"},
    "ig_anatoliaconcept_cbba": {"city": "Cochabamba, Bolivia", "origin": "Anatolia Concept Cochabamba (Instagram)", "people_rule": "PERSONAS PERMITIDAS (cuenta oficial Bolivia)"},
    "ig_anatolia_santacruz": {"city": "Santa Cruz, Bolivia", "origin": "Anatolia Concept Santa Cruz (Instagram)", "people_rule": "PERSONAS PERMITIDAS (cuenta oficial Bolivia)"},
    "ig_anatoliaconcept_lapaz": {"city": "La Paz, Bolivia", "origin": "Anatolia Concept La Paz (Instagram)", "people_rule": "PERSONAS PERMITIDAS (cuenta oficial Bolivia)"},
    "ig_casalfombras": {"city": "Externa / Perú (SOLO PRODUCTO)", "origin": "Referencia externa @casalfombras (Instagram)", "people_rule": "PROHIBIDO MOSTRAR PERSONAS — usar únicamente tramos 100% limpios de producto/ambiente"},
    "ig_alfombras_turcas": {"city": "Externa / Perú (SOLO PRODUCTO)", "origin": "Referencia externa @alfombras.turcas (Instagram)", "people_rule": "PROHIBIDO MOSTRAR PERSONAS — usar únicamente tramos 100% limpios de producto/ambiente"},
    "ig_mundo_de_alfombras": {"city": "Externa / Perú (SOLO PRODUCTO)", "origin": "Referencia externa @mundo_de_alfombras (Instagram)", "people_rule": "PROHIBIDO MOSTRAR PERSONAS — usar únicamente tramos 100% limpios de producto/ambiente"},
    "tt_anatoliaconcept": {"city": "Externa / Lima-Perú (SOLO PRODUCTO)", "origin": "Referencia externa @anatoliaconcept Lima (TikTok)", "people_rule": "PROHIBIDO MOSTRAR PERSONAS ni direcciones de Perú — usar únicamente tramos limpios de producto/ambiente"},
    "tt_casalfombras": {"city": "Externa / Perú (SOLO PRODUCTO)", "origin": "Referencia externa @casalfombras (TikTok)", "people_rule": "PROHIBIDO MOSTRAR PERSONAS ni direcciones de Perú — usar únicamente tramos limpios de producto/ambiente"},
    "tt_alfombras_turcas": {"city": "Externa / Perú (SOLO PRODUCTO)", "origin": "Referencia externa @alfombras.turcas (TikTok)", "people_rule": "PROHIBIDO MOSTRAR PERSONAS ni direcciones de Perú — usar únicamente tramos limpios de producto/ambiente"},
    "tt_alfombrasturcas": {"city": "Externa / Perú (SOLO PRODUCTO)", "origin": "Referencia externa @alfombrasturcas (TikTok)", "people_rule": "PROHIBIDO MOSTRAR PERSONAS ni direcciones de Perú — usar únicamente tramos limpios de producto/ambiente"},
    "tt_mundo_de_alfombras": {"city": "Externa / Perú (SOLO PRODUCTO)", "origin": "Referencia externa @mundo_de_alfombras (TikTok)", "people_rule": "PROHIBIDO MOSTRAR PERSONAS ni direcciones de Perú — usar únicamente tramos limpios de producto/ambiente"},
    "local_bolivia_03videos": {"city": "Bolivia (Archivo Local)", "origin": "Archivo local Anatolia Concept Bolivia (03-Videos)", "people_rule": "PERSONAS PERMITIDAS (material oficial Bolivia)"},
    "local_externa_03videos": {"city": "Externa / Perú (Archivo Local - SOLO PRODUCTO)", "origin": "Archivo local externo / Perú (03-Videos)", "people_rule": "PROHIBIDO MOSTRAR PERSONAS ni direcciones de Perú — usar únicamente tramos limpios de producto/ambiente"},
    "ig_anatolia_concept_pe": {"city": "Externa / Lima-Perú (SOLO PRODUCTO)", "origin": "Referencia hermana @anatolia.concept Lima (Instagram)", "people_rule": "PROHIBIDO MOSTRAR PERSONAS ni direcciones de Perú — usar únicamente tramos limpios de producto/ambiente"},
    "fb_casaalfombras": {"city": "Externa / Perú (SOLO PRODUCTO)", "origin": "Referencia externa Casa Alfombras Sehrazat (Facebook)", "people_rule": "PROHIBIDO MOSTRAR PERSONAS ni direcciones de Perú — usar únicamente tramos limpios de producto/ambiente"},
    "fb_casalfombrasoficial": {"city": "Externa / Perú (SOLO PRODUCTO)", "origin": "Referencia externa Casalfombras Oficial (Facebook)", "people_rule": "PROHIBIDO MOSTRAR PERSONAS ni direcciones de Perú — usar únicamente tramos limpios de producto/ambiente"},
    "fb_alfombras_turcas": {"city": "Externa / Perú (SOLO PRODUCTO)", "origin": "Referencia externa Alfombras Turcas (Facebook)", "people_rule": "PROHIBIDO MOSTRAR PERSONAS ni direcciones de Perú — usar únicamente tramos limpios de producto/ambiente"},
    "fb_anatoliaconcept_pe": {"city": "Externa / Lima-Perú (SOLO PRODUCTO)", "origin": "Referencia hermana Anatolia Concept Lima (Facebook)", "people_rule": "PROHIBIDO MOSTRAR PERSONAS ni direcciones de Perú — usar únicamente tramos limpios de producto/ambiente"},
    "ig_anatoliaconcept_cl": {"city": "Concepción, Chile", "origin": "Anatolia Concept Concepción (Instagram)", "people_rule": "PERSONAS PERMITIDAS para campañas de Chile (cuenta oficial Concepción)"},
    "fb_anatoliaconcept_cl": {"city": "Concepción, Chile", "origin": "Anatolia Concept Concepción (Facebook)", "people_rule": "PERSONAS PERMITIDAS para campañas de Chile (cuenta oficial Concepción)"},
}

CATEGORY_LABELS_ES = {
    "living_room_reveal": "Revelación de Sala / Living",
    "unrolling_action": "Acción de Desenrollado de Alfombra",
    "showroom_tour": "Recorrido por Showroom / Tienda",
    "texture_macro": "Detalle Macro de Textura y Tejido",
    "presenter_pitch": "Presentador / Asesoría a Cámara",
    "promo_flyer_motion": "Pieza Promocional / Flyer Animado",
    "comparison_carousel": "Comparativa / Carrusel de Modelos",
    "lifestyle_walk": "Estilo de Vida / Pisada / Ambiente",
    "dining_room_reveal": "Revelación de Comedor",
    "craft_detail": "Oficio / Remallado / Corte a Medida",
    "bedroom_reveal": "Revelación de Dormitorio",
    "before_after_transform": "Transformación Antes y Después",
}


def clean_caption(raw_text: str) -> str:
    if not raw_text:
        return ""
    txt = raw_text.replace("\r\n", "\n").replace("\r", "\n").strip()
    # Collapse excessive whitespace & newlines
    lines = [re.sub(r"\s+", " ", ln).strip() for ln in txt.split("\n")]
    lines = [ln for ln in lines if ln]
    joined = " · ".join(lines)
    # Trim hashtag floods (> 6 hashtags at the end) while preserving meaningful body text
    m = re.search(r"(#\S+\s*){5,}$", joined)
    if m and m.start() > 25:
        joined = joined[:m.start()].strip(" ·-")
    return joined[:480]


def format_date(d: str) -> str:
    if d and len(str(d)) == 8 and str(d).isdigit():
        s = str(d)
        return f"{s[:4]}-{s[4:6]}-{s[6:8]}"
    return ""


def detect_topics(blob: str, cat: str) -> list[str]:
    b = blob.lower()
    topics = []
    rules = [
        ("oferta_descuento", r"oferta|descuento|%|off\b|promo|remate|liquidaci|black friday|cyber|2x1|gratis|precio"),
        ("navidad_fiestas", r"navidad|navideñ|diciembre|año nuevo|nochebuena|regalo navideñ|santa claus|pap[aá] noel|gorro navideñ|árbol de navidad"),
        ("fexpocruz_feria", r"fexpocruz|expocruz|feria|stand|pabell"),
        ("frio_calidez", r"fr[ií]o|invierno|calidez|c[aá]lid|abrigo|frente fr[ií]o|acogedor"),
        ("medida_personalizada", r"a la medida|medida|forma|redonda|ovalada|remall|cort[ea]|personaliz"),
        ("calidad_hipoalergenica", r"hipoalerg|algod[oó]n|polipropileno|viscosa|seda|lavable|antidesliz|f[aá]cil limpieza|turca|turqu[ií]a|bamb[uú]|lana"),
        ("sala_living", r"\bsala\b|living|sof[aá]|sill[oó]n|mesa de centro"),
        ("comedor", r"comedor|sillas de comedor|mesa de comedor"),
        ("dormitorio", r"dormitorio|cama|habitaci[oó]n|cuarto|rec[aá]mara"),
        ("marmol_oro_lujo", r"m[aá]rmol|dorado|oro\b|brillo|seda|lujo|elegante|sofisticad|minimal"),
        ("vintage_persa_clasica", r"vintage|persa|medall[oó]n|cl[aá]sic|otomana|tradicional|patina|desgastad"),
        ("showroom_visita", r"showroom|tienda|sucursal|vis[ií]tanos|avenida|av\.|esperamos|horarios|whatsapp"),
        ("envio_bolivia", r"env[ií]o|todo el pa[ií]s|bolivia|cochabamba|santa cruz|la paz"),
    ]
    for tag, pat in rules:
        if re.search(pat, b):
            topics.append(tag)
    if cat == "unrolling_action" and "desenrollado_satisfactorio" not in topics:
        topics.append("desenrollado_satisfactorio")
    if cat == "texture_macro" and "textura_sensorial" not in topics:
        topics.append("textura_sensorial")
    if cat == "before_after_transform" and "antes_y_despues" not in topics:
        topics.append("antes_y_despues")
    if cat == "craft_detail" and "oficio_artesanal" not in topics:
        topics.append("oficio_artesanal")
    return topics[:8]


def assign_remix_roles(item: dict, safe_segs: list, unbroken: list) -> list[str]:
    if item["policy_status"] == "BLOCKED_HAS_PEOPLE":
        return ["BLOCKED_DO_NOT_USE"]
    roles = []
    cat = item.get("primary_category", "")
    q = item.get("visual_quality") or 0
    h = item.get("hook_potential") or 0
    txt = bool(item.get("burned_in_text"))
    has_clean_seg = any(not s.get("has_people") for s in safe_segs)

    if h >= 8 and q >= 7 and not txt:
        roles.append("HOOK_0_2S")
    if cat == "unrolling_action":
        roles.append("UNROLL_ACTION")
    if cat == "texture_macro":
        roles.append("TEXTURE_MACRO_PROOF")
    if cat in ("living_room_reveal", "dining_room_reveal", "bedroom_reveal", "before_after_transform"):
        roles.append("ROOM_REVEAL_PAYOFF")
    if cat == "showroom_tour":
        roles.append("SHOWROOM_TRUST")
    if cat == "presenter_pitch" and item.get("people_allowed"):
        roles.append("PRESENTER_PITCH")
    if cat == "craft_detail":
        roles.append("CRAFT_AUTHORITY")
    if cat == "lifestyle_walk":
        roles.append("LIFESTYLE_MOTION")
    if cat == "comparison_carousel":
        roles.append("CATALOG_VARIETY")
    if cat == "promo_flyer_motion":
        roles.append("PROMO_REFERENCE_ONLY")

    if not txt and q >= 7 and cat not in ("presenter_pitch", "promo_flyer_motion") and (item.get("people_allowed") or has_clean_seg):
        roles.append("VO_CLEAN_BED")
    if not txt and q >= 8 and cat in ("living_room_reveal", "texture_macro", "dining_room_reveal", "bedroom_reveal", "unrolling_action", "lifestyle_walk"):
        roles.append("OFFER_BACKDROP")
    if unbroken:
        roles.append("UNBROKEN_LONG_TAKE")

    if not roles:
        roles.append("SECONDARY_CUTAWAY")
    # Deduplicate preserving order
    return list(dict.fromkeys(roles))


def assign_voiceover_fit(item: dict, safe_segs: list) -> tuple[str, bool]:
    if item["policy_status"] == "BLOCKED_HAS_PEOPLE":
        return ("BLOCKED_POLICY", False)
    cat = item.get("primary_category", "")
    txt = bool(item.get("burned_in_text"))
    q = item.get("visual_quality") or 0
    trim_only = item["policy_status"] == "USABLE_TRIM_ONLY_NO_PEOPLE"

    if cat == "presenter_pitch":
        if item.get("people_allowed"):
            return ("BOLIVIA_PRESENTER_AUDIO", False)
        return ("BLOCKED_POLICY", False)
    if cat == "promo_flyer_motion":
        return ("CAUTION_PROMO_GRAPHICS", False)
    if not txt and q >= 7:
        if trim_only:
            return ("USABLE_WITH_TRIM_VO_SAFE", True if safe_segs else False)
        return ("IDEAL_CLEAN_BROLL", True)
    if txt:
        return ("CAUTION_BURNED_TEXT", False)
    return ("USABLE_BROLL_STANDARD", q >= 7)


def assign_campaign_uses(item: dict, roles: list[str], topics: list[str]) -> list[str]:
    if item["policy_status"] == "BLOCKED_HAS_PEOPLE":
        return ["no_usar"]
    uses = []
    q = item.get("visual_quality") or 0
    txt = bool(item.get("burned_in_text"))
    cat = item.get("primary_category", "")
    if q >= 8 and not txt:
        uses.append("lujo_editorial")
    if "OFFER_BACKDROP" in roles or "VO_CLEAN_BED" in roles:
        uses.append("anuncio_oferta_con_voz_en_off")
    if cat in ("unrolling_action", "before_after_transform", "living_room_reveal"):
        uses.append("transformacion_de_ambiente")
    if cat in ("texture_macro", "craft_detail"):
        uses.append("prueba_de_calidad_y_textura")
    if cat in ("showroom_tour", "presenter_pitch") and item.get("people_allowed"):
        uses.append("confianza_tienda_bolivia")
    if "navidad_fiestas" in topics:
        uses.append("campana_navidad_diciembre")
    if "oferta_descuento" in topics:
        uses.append("promo_descuento_directo")
    if "medida_personalizada" in topics:
        uses.append("alfombras_a_medida")
    if "frio_calidez" in topics:
        uses.append("temporada_frio_hogar")
    if not uses:
        uses.append("broll_apoyo_remix")
    return list(dict.fromkeys(uses))[:5]


def recommend_music_and_grade(item: dict, topics: list[str]) -> tuple[list[str], str]:
    cat = item.get("primary_category", "")
    colors = " ".join(item.get("dominant_colors") or []).lower()
    styles = " ".join(item.get("rug_styles") or []).lower()
    blob = f"{colors} {styles} {' '.join(topics)}"

    if "navidad_fiestas" in topics:
        playlists = ["05_real_vinyl_jazz_trio", "04_european_felt_piano_strings", "10_ads_safe_boutique_jazz_lounge"]
        grade = "quiet_luxury_gold"
    elif cat == "craft_detail" or any(k in blob for k in ("persa", "turca", "otomana", "terracota", "rojo", "burdeos", "medall")):
        playlists = ["01_istanbul_anatolian_modern", "02_turkish_atelier_oud_kanun", "08_ads_safe_anatolian_organic"]
        grade = "terracotta_dtc_clean" if "terracota" in blob or "rojo" in blob else "warm_linen_editorial"
    elif any(k in blob for k in ("negro", "oro", "dorado", "mármol", "marmol", "antracita", "azul petróleo", "azul marino")):
        playlists = ["07_minimal_analog_architecture", "01_istanbul_anatolian_modern", "08_ads_safe_anatolian_organic"]
        grade = "quiet_luxury_gold" if ("oro" in blob or "dorado" in blob) else "warm_obsidian_contrast"
    elif cat in ("unrolling_action", "before_after_transform", "comparison_carousel"):
        playlists = ["03_khruangbin_analog_groove", "06_french_chic_mediterranean", "08_ads_safe_anatolian_organic"]
        grade = "terracotta_dtc_clean"
    elif cat == "texture_macro":
        playlists = ["04_european_felt_piano_strings", "07_minimal_analog_architecture", "09_ads_safe_felt_piano_chamber"]
        grade = "warm_linen_editorial"
    elif any(k in blob for k in ("crema", "beige", "blanco", "marfil", "arena", "nórdic", "minimal")):
        playlists = ["06_french_chic_mediterranean", "04_european_felt_piano_strings", "09_ads_safe_felt_piano_chamber"]
        grade = "scandi_daylight" if "blanco" in blob else "warm_linen_editorial"
    else:
        playlists = ["05_real_vinyl_jazz_trio", "03_khruangbin_analog_groove", "10_ads_safe_boutique_jazz_lounge"]
        grade = "arch_digest_natural"
    return playlists, grade


def build_agent_description(item: dict, social: dict, safe_segs: list, unbroken: list,
                            roles: list[str], vo_fit: str, offer_safe: bool,
                            playlists: list[str], grade: str, topics: list[str]) -> tuple[str, str]:
    acc_info = ACCOUNT_META.get(item["account"], {"city": "Bolivia", "origin": item["account"], "people_rule": "Verificar política"})
    cat_es = CATEGORY_LABELS_ES.get(item.get("primary_category", ""), item.get("primary_category", ""))
    fps = float(item.get("fps") or 30.0)
    res_txt = f"{item.get('width', 0)}×{item.get('height', 0)} · {item.get('orientation', 'vertical')} · {item.get('duration', 0)}s · {fps:.0f}fps"

    parts = []
    parts.append(f"Escena: {item.get('summary_es', '').strip()}")
    if item.get("gancho"):
        parts.append(f"Gancho (0–2s): {str(item.get('gancho')).strip()}")
    if item.get("idea_reutilizar"):
        parts.append(f"Idea creativa / uso sugerido: {str(item.get('idea_reutilizar')).strip()}")
    if item.get("ai_enhance_idea"):
        parts.append(f"Complemento IA (Higgsfield/Runway): {str(item.get('ai_enhance_idea')).strip()}")

    if safe_segs:
        seg_strs = []
        for s in safe_segs[:4]:
            tag = "personas OK" if s.get("has_people") else "sin personas"
            seg_strs.append(f"{s['start']}s–{s['end']}s ({tag}): {s.get('desc', '').strip()}")
        parts.append("Tramos disponibles: " + " | ".join(seg_strs))
    else:
        parts.append("Tramos disponibles: ninguno aprobado (política de personas).")

    if unbroken:
        ub_strs = [f"{u['start']}s–{u['end']}s ({u['span_dur']}s plano continuo)" for u in unbroken[:3]]
        parts.append("Planos continuos sin corte interno: " + " | ".join(ub_strs))

    styles_str = ", ".join(item.get("rug_styles") or []) or "—"
    colors_str = ", ".join(item.get("dominant_colors") or []) or "—"
    motion_str = item.get("camera_motion") or "—"
    parts.append(
        f"Detalles: {cat_es} · Estilos: {styles_str} · Colores: {colors_str} · Cámara: {motion_str} · "
        f"Texto incrustado: {'sí' if item.get('burned_in_text') else 'no'} · Técnico: {res_txt}."
    )

    cap = social.get("caption_clean") or ""
    eng_bits = []
    if social.get("view_count"):
        eng_bits.append(f"{social['view_count']:,} vistas")
    if social.get("like_count"):
        eng_bits.append(f"{social['like_count']:,} likes")
    if social.get("upload_date"):
        eng_bits.append(social["upload_date"])
    eng_str = f" ({', '.join(eng_bits)})" if eng_bits else ""
    if cap:
        parts.append(f"Contexto original ({acc_info['origin']} · {acc_info['city']}{eng_str}): \"{cap}\"")
    else:
        parts.append(f"Origen: {acc_info['origin']} · {acc_info['city']}{eng_str}.")

    parts.append(f"Política de personas: {acc_info['people_rule']}.")

    full_desc = "\n".join(parts)

    first_sentence = re.split(r"(?<=[.!?])\s+", (item.get("summary_es") or "").strip())[0]
    one_line = f"{cat_es} ({acc_info['city']}): {first_sentence}"
    return full_desc, one_line


def main():
    cat = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    ls_list = json.loads(LONGSHOTS_PATH.read_text(encoding="utf-8")) if LONGSHOTS_PATH.exists() else []
    ls_by_key = collections.defaultdict(list)
    for u in ls_list:
        ls_by_key[u["key"]].append({
            "start": u["start"],
            "end": u["end"],
            "span_dur": u["span_dur"],
            "has_people": bool(u.get("has_people")),
            "desc": u.get("desc", ""),
        })

    # Pre-index all .info.json files
    info_map = {}
    for p in RAW_DIR.rglob("*.info.json"):
        acc = p.parent.name
        vid_id = p.name.replace(".info.json", "")
        key = f"{acc}/{vid_id}"
        try:
            d = json.loads(p.read_text(encoding="utf-8"))
            info_map[key] = d
        except Exception:
            pass
    print(f"Loaded {len(info_map)} raw .info.json metadata files.")

    enriched_unique = []
    role_counts = collections.Counter()
    vofit_counts = collections.Counter()
    with_views = 0
    with_caption = 0

    for item in cat:
        key = item["key"]
        info = info_map.get(key, {})
        raw_cap = info.get("description") or item.get("caption") or item.get("title") or ""
        cap_clean = clean_caption(raw_cap)
        if cap_clean and not item.get("duplicate_of"):
            with_caption += 1
        views = int(info.get("view_count") or 0)
        likes = int(info.get("like_count") or 0)
        if (views > 0 or likes > 0) and not item.get("duplicate_of"):
            with_views += 1

        acc_info = ACCOUNT_META.get(item["account"], {"city": "Bolivia", "origin": item["account"], "people_rule": "Verificar"})
        social = {
            "caption_clean": cap_clean,
            "post_title": (info.get("title") or item.get("title") or "")[:180],
            "webpage_url": info.get("webpage_url") or "",
            "upload_date": format_date(info.get("upload_date") or ""),
            "view_count": views,
            "like_count": likes,
            "comment_count": int(info.get("comment_count") or 0),
            "branch_city": acc_info["city"],
            "account_origin": acc_info["origin"],
        }

        safe_segs = [s for s in (item.get("usable_segments") or []) if item.get("people_allowed") or not s.get("has_people")]
        unbroken = ls_by_key.get(key, [])
        blob = " ".join([
            item.get("summary_es") or "",
            cap_clean,
            social["post_title"],
            " ".join(item.get("rug_styles") or []),
            " ".join(item.get("dominant_colors") or []),
            " ".join(s.get("desc", "") for s in safe_segs),
        ])
        topics = detect_topics(blob, item.get("primary_category", ""))
        roles = assign_remix_roles(item, safe_segs, unbroken)
        vo_fit, offer_safe = assign_voiceover_fit(item, safe_segs)
        camp_uses = assign_campaign_uses(item, roles, topics)
        playlists, grade = recommend_music_and_grade(item, topics)
        fps = float(item.get("fps") or 30.0)
        slowmo_ok = fps >= 48.0

        agent_desc, one_line = build_agent_description(
            item, social, safe_segs, unbroken, roles, vo_fit, offer_safe, playlists, grade, topics
        )

        # Attach rich context back to catalog item (fully backwards-compatible)
        item["social_context"] = social
        item["topic_tags"] = topics
        item["remix_roles"] = roles
        item["campaign_uses"] = camp_uses
        item["voiceover_fit"] = vo_fit
        item["offer_overlay_safe"] = offer_safe
        item["recommended_playlists"] = playlists
        item["recommended_grade"] = grade
        item["slowmo_allowed"] = slowmo_ok
        item["unbroken_shots"] = unbroken
        item["one_line_context"] = one_line
        item["agent_description"] = agent_desc

        if not item.get("duplicate_of"):
            for r in roles:
                role_counts[r] += 1
            vofit_counts[vo_fit] += 1
            enriched_unique.append({
                "key": key,
                "account": item["account"],
                "branch_city": acc_info["city"],
                "policy_status": item["policy_status"],
                "people_allowed": bool(item.get("people_allowed")),
                "primary_category": item.get("primary_category", ""),
                "visual_quality": item.get("visual_quality", 0),
                "hook_potential": item.get("hook_potential", 0),
                "duration": item.get("duration", 0),
                "fps": round(fps, 1),
                "resolution": f"{item.get('width', 0)}x{item.get('height', 0)}",
                "orientation": item.get("orientation", "vertical"),
                "slowmo_allowed": slowmo_ok,
                "burned_in_text": bool(item.get("burned_in_text")),
                "rug_styles": item.get("rug_styles") or [],
                "dominant_colors": item.get("dominant_colors") or [],
                "camera_motion": item.get("camera_motion", ""),
                "summary_es": item.get("summary_es", ""),
                "gancho": item.get("gancho", ""),
                "idea_reutilizar": item.get("idea_reutilizar", ""),
                "ai_enhance_idea": item.get("ai_enhance_idea", ""),
                "one_line_context": one_line,
                "agent_description": agent_desc,
                "usable_segments_safe": safe_segs,
                "unbroken_shots": unbroken,
                "remix_roles": roles,
                "campaign_uses": camp_uses,
                "topic_tags": topics,
                "voiceover_fit": vo_fit,
                "offer_overlay_safe": offer_safe,
                "recommended_playlists": playlists,
                "recommended_grade": grade,
                "social_context": social,
                "video_path": item.get("video_path", ""),
                "sheet_path": item.get("sheet_path", ""),
            })

    # 1) Save enriched catalog.json
    CATALOG_PATH.write_text(json.dumps(cat, ensure_ascii=False, indent=2), encoding="utf-8")

    # 2) Save standalone video_descriptions_master.json (621 unique)
    OUT_MASTER.write_text(json.dumps(enriched_unique, ensure_ascii=False, indent=2), encoding="utf-8")

    # 3) Write per-account Markdown dossiers so humans & agents can browse cleanly by account
    OUT_BY_ACC.mkdir(parents=True, exist_ok=True)
    by_acc = collections.defaultdict(list)
    for v in enriched_unique:
        by_acc[v["account"]].append(v)

    for acc, rows in sorted(by_acc.items()):
        rows.sort(key=lambda r: (r["policy_status"] != "BLOCKED_HAS_PEOPLE", r["offer_overlay_safe"], r["visual_quality"], r["hook_potential"]), reverse=True)
        meta = ACCOUNT_META.get(acc, {"city": "", "origin": acc, "people_rule": ""})
        md = [
            f"# Catálogo de Descripciones y Contexto — `{acc}` ({len(rows)} videos únicos)",
            "",
            f"- **Origen:** {meta['origin']} ({meta['city']})",
            f"- **Política de Personas:** {meta['people_rule']}",
            f"- **Consulta rápida CLI:** `py -3.14 scripts/query_assets.py videos --account {acc} --full`",
            "",
            "---",
            "",
        ]
        for v in rows:
            sc = v["social_context"]
            stats_line = f"Q={v['visual_quality']}/10 · Hook={v['hook_potential']}/10 · {v['duration']}s · {v['resolution']} @ {v['fps']}fps"
            if sc.get("view_count"):
                stats_line += f" · {sc['view_count']:,} vistas"
            if sc.get("like_count"):
                stats_line += f" · {sc['like_count']:,} likes"
            md.append(f"## `{v['key']}` — {CATEGORY_LABELS_ES.get(v['primary_category'], v['primary_category'])}")
            md.append(f"- **Política y Técnico:** `{v['policy_status']}` | {stats_line} | Texto incrustado: `{'sí' if v['burned_in_text'] else 'no'}`")
            md.append(f"- **Descripción Visual:** {v['summary_es']}")
            if sc.get("caption_clean"):
                md.append(f"- **Contexto Original ({sc.get('upload_date') or 's/f'}):** {sc['caption_clean']}")
            if v["usable_segments_safe"]:
                seg_txt = " ; ".join(f"`{s['start']}–{s['end']}s` ({'personas OK' if s.get('has_people') else 'limpio'}): {s.get('desc','')}" for s in v["usable_segments_safe"])
                md.append(f"- **Tramos Disponibles:** {seg_txt}")
            if v["unbroken_shots"]:
                ub_txt = " ; ".join(f"`{u['start']}–{u['end']}s` ({u['span_dur']}s continuo)" for u in v["unbroken_shots"])
                md.append(f"- **Planos Continuos (`scdet`):** {ub_txt}")
            md.append(f"- **Producto y Cámara:** Colores: `{', '.join(v['dominant_colors'])}` | Estilos: `{', '.join(v['rug_styles'])}` | Cámara: {v['camera_motion']}")
            if sc.get("webpage_url"):
                md.append(f"- **Post Original:** {sc['webpage_url']}")
            md.append("")
        (OUT_BY_ACC / f"{acc}.md").write_text("\n".join(md), encoding="utf-8")

    # 4) Write concise Skill reference guide explaining how Opus 5.5 accesses all 621 descriptions
    top_clean = [v for v in enriched_unique if v["offer_overlay_safe"] and v["visual_quality"] >= 8]
    top_clean.sort(key=lambda v: (v["visual_quality"], v["hook_potential"], v["social_context"].get("view_count", 0)), reverse=True)
    top_viral = sorted([v for v in enriched_unique if v["policy_status"] != "BLOCKED_HAS_PEOPLE" and v["social_context"].get("view_count", 0) > 0],
                       key=lambda v: v["social_context"]["view_count"], reverse=True)

    idx = [
        f"# Índice Maestro de Descripciones y Contexto de Videos ({len(enriched_unique)} Videos Únicos)",
        "",
        "Cada uno de los **621 videos únicos** tiene ahora un dossier completo de contexto que une:",
        "1. **Descripción visual detallada** (análisis cuadro por cuadro + tramos utilizables con timestamps exactos).",
        "2. **Contexto original de publicación** (texto/caption real de Facebook, Instagram o TikTok, ciudad/sucursal, fecha, vistas y likes).",
        "3. **Inteligencia de edición para Opus 5.5** (`remix_roles`, `campaign_uses`, `voiceover_fit`, `offer_overlay_safe`, `unbroken_shots`, `slowmo_allowed`, playlists recomendadas y color grade).",
        "",
        "## Cómo consultar descripciones sin gastar ventana de contexto",
        "```powershell",
        "# Buscar por palabra clave en descripciones, captions originales, colores o temas:",
        "py -3.14 scripts/query_assets.py videos --search \"marmol\" --vo-clean --full --limit 10",
        "",
        "# Filtrar por rol exacto de remix (HOOK_0_2S, UNROLL_ACTION, TEXTURE_MACRO_PROOF, ROOM_REVEAL_PAYOFF, VO_CLEAN_BED, OFFER_BACKDROP, SHOWROOM_TRUST, PRESENTER_PITCH):",
        "py -3.14 scripts/query_assets.py videos --role HOOK_0_2S --no-people --full --limit 10",
        "",
        "# Ordenar por videos que ya tuvieron mejor rendimiento orgánico (vistas/likes):",
        "py -3.14 scripts/query_assets.py videos --sort viral --full --limit 10",
        "",
        "# Leer el dossier COMPLETO (sin recortes) de un video específico antes de editar:",
        "py -3.14 scripts/query_assets.py describe fb_AnatoliaconceptSC/1574520983582936",
        "```",
        "",
        "## Distribución de Contexto y Roles (621 Videos Únicos)",
        f"- **Con caption/contexto social original:** {with_caption}/{len(enriched_unique)}",
        f"- **Con métricas orgánicas (vistas/likes):** {with_views}/{len(enriched_unique)}",
        f"- **Compatibilidad con Voz en Off / Ofertas:** {dict(vofit_counts)}",
        f"- **Roles de Remix disponibles:** {dict(role_counts)}",
        "",
        "## Archivos Maestros de Descripciones",
        "- JSON maestro completo (621 videos): `c:\\Users\\alios\\Downloads\\anatolia_video_factory\\analysis\\video_descriptions_master.json`",
        "- Catálogos legibles por cuenta (12 `.md`): `c:\\Users\\alios\\Downloads\\anatolia_video_factory\\analysis\\video_descriptions_by_account\\`",
        "",
        "## Top 15 Videos Más Virales (Contexto Orgánico Comprobado)",
        "| Video Key | Vistas | Categoría | Política | Resumen y Contexto Rápido |",
        "| :--- | :---: | :--- | :--- | :--- |",
    ]
    for v in top_viral[:15]:
        idx.append(f"| `{v['key']}` | {v['social_context']['view_count']:,} | `{v['primary_category']}` | `{v['policy_status']}` | {v['one_line_context'][:145]} |")
    idx.extend([
        "",
        "## Top 20 Clips Limpios sin Texto Incrustado (`Q>=8`)",
        "| Video Key | Q/H | Dur / FPS | Resumen |",
        "| :--- | :---: | :---: | :--- |",
    ])
    for v in top_clean[:20]:
        idx.append(f"| `{v['key']}` | {v['visual_quality']}/{v['hook_potential']} | {v['duration']}s @ {v['fps']}fps | {v['summary_es'][:140]} |")

    SKILL_REF_INDEX.write_text("\n".join(idx), encoding="utf-8")

    print(f"=== ENRICHMENT COMPLETE ===")
    print(f"  Unique videos enriched:   {len(enriched_unique)}")
    print(f"  With original caption:    {with_caption}/{len(enriched_unique)}")
    print(f"  With views/likes metrics: {with_views}/{len(enriched_unique)}")
    print(f"  VO compatibility dist:    {dict(vofit_counts)}")
    print(f"  Top remix roles:          {dict(role_counts.most_common(10))}")
    print(f"  Per-account MD files:     {len(by_acc)} in {OUT_BY_ACC}")
    print(f"  Master JSON size:         {OUT_MASTER.stat().st_size / 1e6:.2f} MB")


if __name__ == "__main__":
    main()
