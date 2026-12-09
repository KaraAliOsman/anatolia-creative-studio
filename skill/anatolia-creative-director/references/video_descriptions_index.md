# Índice Maestro de Descripciones y Contexto de Videos (621 Videos Únicos)

Cada uno de los **621 videos únicos** tiene ahora un dossier completo de contexto que une:
1. **Descripción visual detallada** (análisis cuadro por cuadro + tramos utilizables con timestamps exactos).
2. **Contexto original de publicación** (texto/caption real de Facebook, Instagram o TikTok, ciudad/sucursal, fecha, vistas y likes).
3. **Inteligencia de edición para Opus 5.5** (`remix_roles`, `campaign_uses`, `voiceover_fit`, `offer_overlay_safe`, `unbroken_shots`, `slowmo_allowed`, playlists recomendadas y color grade).

## Cómo consultar descripciones sin gastar ventana de contexto
```powershell
# Buscar por palabra clave en descripciones, captions originales, colores o temas:
py -3.14 scripts/query_assets.py videos --search "marmol" --vo-clean --full --limit 10

# Filtrar por rol exacto de remix (HOOK_0_2S, UNROLL_ACTION, TEXTURE_MACRO_PROOF, ROOM_REVEAL_PAYOFF, VO_CLEAN_BED, OFFER_BACKDROP, SHOWROOM_TRUST, PRESENTER_PITCH):
py -3.14 scripts/query_assets.py videos --role HOOK_0_2S --no-people --full --limit 10

# Ordenar por videos que ya tuvieron mejor rendimiento orgánico (vistas/likes):
py -3.14 scripts/query_assets.py videos --sort viral --full --limit 10

# Leer el dossier COMPLETO (sin recortes) de un video específico antes de editar:
py -3.14 scripts/query_assets.py describe fb_AnatoliaconceptSC/1574520983582936
```

## Distribución de Contexto y Roles (621 Videos Únicos)
- **Con caption/contexto social original:** 620/621
- **Con métricas orgánicas (vistas/likes):** 620/621
- **Compatibilidad con Voz en Off / Ofertas:** {'CAUTION_BURNED_TEXT': 157, 'USABLE_WITH_TRIM_VO_SAFE': 48, 'IDEAL_CLEAN_BROLL': 81, 'BLOCKED_POLICY': 31, 'BOLIVIA_PRESENTER_AUDIO': 38, 'CAUTION_PROMO_GRAPHICS': 51, 'USABLE_BROLL_STANDARD': 215}
- **Roles de Remix disponibles:** {'TEXTURE_MACRO_PROOF': 65, 'ROOM_REVEAL_PAYOFF': 197, 'CATALOG_VARIETY': 45, 'HOOK_0_2S': 46, 'UNROLL_ACTION': 75, 'VO_CLEAN_BED': 128, 'OFFER_BACKDROP': 74, 'UNBROKEN_LONG_TAKE': 81, 'LIFESTYLE_MOTION': 36, 'SECONDARY_CUTAWAY': 13, 'PRESENTER_PITCH': 38, 'PROMO_REFERENCE_ONLY': 51, 'SHOWROOM_TRUST': 74, 'BLOCKED_DO_NOT_USE': 18, 'CRAFT_AUTHORITY': 9}

## Archivos Maestros de Descripciones
- JSON maestro completo (621 videos): `c:\Users\alios\Downloads\anatolia_video_factory\analysis\video_descriptions_master.json`
- Catálogos legibles por cuenta (12 `.md`): `c:\Users\alios\Downloads\anatolia_video_factory\analysis\video_descriptions_by_account\`

## Top 15 Videos Más Virales (Contexto Orgánico Comprobado)
| Video Key | Vistas | Categoría | Política | Resumen y Contexto Rápido |
| :--- | :---: | :--- | :--- | :--- |
| `fb_anatoliaconcept_lp/777976511066008` | 124,416 | `promo_flyer_motion` | `USABLE_FULL` | Pieza Promocional / Flyer Animado (La Paz, Bolivia): Anuncio de 64,5 s en vertical (720x1280) de la marca Homeva (página hermana, no Anatolia). [ |
| `fb_anatoliabolivia/720896931082370` | 61,200 | `presenter_pitch` | `USABLE_FULL` | Presentador / Asesoría a Cámara (Cochabamba / Bolivia): Promoción navideña con presentadora vestida de verde y gorro de Papá Noel en el showroom  |
| `fb_anatoliabolivia/2491647214667469` | 54,778 | `living_room_reveal` | `USABLE_FULL` | Revelación de Sala / Living (Cochabamba / Bolivia): Compilación en alta resolución (1440x2560) de nueve tomas limpias sin texto ni personas mostr |
| `fb_anatoliabolivia/1496482475608354` | 30,617 | `living_room_reveal` | `USABLE_FULL` | Revelación de Sala / Living (Cochabamba / Bolivia): Excelente B-roll limpio sin texto superpuesto ni personas; abre con vitrina de tienda (50% de |
| `fb_AnatoliaconceptSC/1841343224312333` | 28,809 | `unrolling_action` | `USABLE_FULL` | Acción de Desenrollado de Alfombra (Santa Cruz, Bolivia): Demostración de alfombras de pasillo (0.80x1.50 m) en showroom: inicia con rollos y tít |
| `fb_anatoliaconcept_lp/1194989941841285` | 27,412 | `lifestyle_walk` | `USABLE_FULL` | Estilo de Vida / Pisada / Ambiente (La Paz, Bolivia): Pieza mixta de 43,7 s (1080x1920). [Roles: LIFESTYLE_MOTION | VO: CAUTION_BURNED_TEXT | Tie |
| `fb_anatoliabolivia/1284319693448532` | 25,194 | `presenter_pitch` | `USABLE_FULL` | Presentador / Asesoría a Cámara (Cochabamba / Bolivia): Video promocional en alta definición de Black Friday en tienda donde una presentadora mue |
| `fb_anatoliabolivia/4055725591389890` | 22,904 | `promo_flyer_motion` | `USABLE_FULL` | Pieza Promocional / Flyer Animado (Cochabamba / Bolivia): Video promocional de nueva colección con tipografía elegante sobre tomas de rollos reci |
| `fb_anatoliaconcept_lp/813083994817304` | 20,840 | `presenter_pitch` | `USABLE_FULL` | Presentador / Asesoría a Cámara (La Paz, Bolivia): Recorrido promocional de Black Friday guiado por una vendedora que muestra descuentos de hasta |
| `fb_anatoliabolivia/3796686240598155` | 17,666 | `living_room_reveal` | `USABLE_FULL` | Revelación de Sala / Living (Cochabamba / Bolivia): Exhibición artística de una alfombra geométrica azul y crema en una habitación rústica antigu |
| `fb_anatoliaconcept_lp/2019853472084099` | 15,778 | `showroom_tour` | `USABLE_FULL` | Recorrido por Showroom / Tienda (La Paz, Bolivia): Video de 53 s en el que la presentadora recorre la tienda Anatolia Concept: presenta la varied |
| `fb_AnatoliaconceptSC/359294658208956` | 15,524 | `promo_flyer_motion` | `USABLE_FULL` | Pieza Promocional / Flyer Animado (Santa Cruz, Bolivia): Animación promocional de texto en baja resolución para Casa Turquaz anunciando un regalo |
| `fb_anatoliaconcept_lp/1856628338658138` | 15,048 | `presenter_pitch` | `USABLE_FULL` | Presentador / Asesoría a Cámara (La Paz, Bolivia): Video promocional de Expocruz con presentadora al inicio y subtítulos detallando beneficios de |
| `fb_anatoliabolivia/1198726488499965` | 14,680 | `unrolling_action` | `USABLE_FULL` | Acción de Desenrollado de Alfombra (Cochabamba / Bolivia): Clip de 15 s en vertical a 1080x1920, de alta resolución. [Roles: HOOK_0_2S/UNROLL_ACT |
| `fb_AnatoliaconceptSC/4403961489858009` | 13,691 | `presenter_pitch` | `USABLE_FULL` | Presentador / Asesoría a Cámara (Santa Cruz, Bolivia): Presentadora en uniforme borgoña promociona la feria Expocruz desde el showroom (#1-#2, #4 |

## Top 20 Clips Limpios Ideales para Voz en Off + Ofertas (`Q>=8`, Sin Texto Quemado)
| Video Key | Q/H | Roles | Música Sugerida | Resumen Rápido |
| :--- | :---: | :--- | :--- | :--- |
| `tt_anatoliaconcept/7463957926353374470` | 9/9 | `HOOK_0_2S, LIFESTYLE_MOTION, VO_CLEAN_BED` | `02_anatolian_organic_house` | Tomas cinematográficas de una alfombra vintage roja y azul sobre escalinatas palaciegas; alterna escenas con modelo vestida de mor |
| `tt_anatoliaconcept/7455422131111873798` | 9/9 | `HOOK_0_2S, ROOM_REVEAL_PAYOFF, VO_CLEAN_BED` | `02_anatolian_organic_house` | Montaje dinámico (aspecto IA) de interiores maximalistas en rojo carmesí y verde esmeralda con alfombras persas y corredor de esca |
| `ig_casalfombras/DY0A2YFtF7B` | 9/9 | `HOOK_0_2S, UNROLL_ACTION, VO_CLEAN_BED` | `02_anatolian_organic_house` | Excelente clip en 1080x1920 sin texto incrustado. El tramo #2-#12 muestra detalles limpios y desenrollados fluidos sobre piso parq |
| `ig_casalfombras/DgqlsCEN9w5` | 9/9 | `HOOK_0_2S, CATALOG_VARIETY, VO_CLEAN_BED` | `02_anatolian_organic_house` | Solo aparece una mano/antebrazo desenrollando la muestra en #1; de #2 a #9 brinda un excelente tramo continuo sin personas compara |
| `ig_anatolia_santacruz/DchOCM2J4vE` | 9/9 | `HOOK_0_2S, ROOM_REVEAL_PAYOFF, VO_CLEAN_BED` | `04_dark_luxury_minimal_pulse` | Transición creativa desde el showroom donde se lanza una alfombra enrollada hacia un dormitorio moderno y elegante con la pieza be |
| `fb_AnatoliaconceptSC/1649910816557600` | 9/8 | `HOOK_0_2S, ROOM_REVEAL_PAYOFF, VO_CLEAN_BED` | `04_dark_luxury_minimal_pulse` | Inicio con plano detalle de alfombra beige de líneas geométricas marrones que se abre hacia una sala elegante de sofás curvos crem |
| `ig_casalfombras/DSk-E7lgegZ` | 9/8 | `HOOK_0_2S, ROOM_REVEAL_PAYOFF, VO_CLEAN_BED` | `04_dark_luxury_minimal_pulse` | Recorrido limpio y sin personas por un dormitorio moderno de madera y cama crema, mostrando cómo viste el espacio una alfombra cla |
| `ig_alfombras_turcas/DaeBzg-D5mT` | 9/8 | `HOOK_0_2S, ROOM_REVEAL_PAYOFF, VO_CLEAN_BED` | `02_anatolian_organic_house` | Hombre acomodando una silla únicamente en #1; de #2 a #9 ofrece excelente metraje limpio sin personas con comedores modernos y pla |
| `ig_alfombras_turcas/Dej8JogisDY` | 9/8 | `HOOK_0_2S, ROOM_REVEAL_PAYOFF, VO_CLEAN_BED` | `04_dark_luxury_minimal_pulse` | Tomas limpias de alta calidad estética sin texto que muestran alfombras integradas en salas modernas, dormitorio y bajo muebles; i |
| `fb_anatoliabolivia/1496482475608354` | 8/8 | `HOOK_0_2S, ROOM_REVEAL_PAYOFF, VO_CLEAN_BED` | `04_dark_luxury_minimal_pulse` | Excelente B-roll limpio sin texto superpuesto ni personas; abre con vitrina de tienda (50% descuento) y recorre dos comedores y tr |
| `fb_anatoliabolivia/1198726488499965` | 8/8 | `HOOK_0_2S, UNROLL_ACTION, VO_CLEAN_BED` | `02_anatolian_organic_house` | Clip de 15 s en vertical a 1080x1920, de alta resolución. Muestra alfombras enrolladas y desenrolladas sobre piso de madera y gris |
| `tt_anatoliaconcept/7471333536209980677` | 8/8 | `HOOK_0_2S, CRAFT_AUTHORITY, VO_CLEAN_BED` | `02_anatolian_organic_house` | Muestra el proceso de corte a medida y remallado de una alfombra moderna gris en forma ovalada; incluye planos limpios de la plant |
| `fb_anatoliabolivia/5607235719393192` | 8/8 | `HOOK_0_2S, ROOM_REVEAL_PAYOFF, VO_CLEAN_BED` | `11_velvet_jazzhop_voiceover_bed` | Vídeo vertical 1080x1920 de 9,4 s, grabado a mano en una sala con sofá reclinable beige, alfombra crema con textura abstracta y un |
| `fb_AnatoliaconceptSC/1433568901965615` | 8/8 | `HOOK_0_2S, ROOM_REVEAL_PAYOFF, VO_CLEAN_BED` | `04_dark_luxury_minimal_pulse` | Breve muestra inicial de textura sostenida a mano en tienda seguida de un recorrido limpio por una sala moderna con sofás curvos c |
| `fb_anatoliabolivia/758268968970473` | 8/8 | `HOOK_0_2S, ROOM_REVEAL_PAYOFF, VO_CLEAN_BED` | `11_velvet_jazzhop_voiceover_bed` | Vídeo vertical nativo (720x1280, 9,6 s) que empieza en primer plano sobre una alfombra gris y negra moteada y, con un movimiento d |
| `fb_anatoliaconcept_lp/1053169369672448` | 8/8 | `HOOK_0_2S, ROOM_REVEAL_PAYOFF, VO_CLEAN_BED` | `02_anatolian_organic_house` | Recorrido continuo de 54 s por una casa residencial de lujo: entrada exterior con puerta de madera y vidrio, recibidor de mármol c |
| `ig_casalfombras/DSTRA2vjjnE` | 8/8 | `HOOK_0_2S, ROOM_REVEAL_PAYOFF, VO_CLEAN_BED` | `02_anatolian_organic_house` | Presentación de alfombra redonda estilo distressed en sala moderna; entre 4.8s y 7.8s aparece una persona acomodando la alfombra ( |
| `ig_casalfombras/DTLcmhojnqX` | 8/8 | `HOOK_0_2S, UNROLL_ACTION, VO_CLEAN_BED` | `02_anatolian_organic_house` | Secuencia limpia sin personas donde se desenrollan y superponen varias alfombras turcas beige, gris desgastado y burdeos clásico s |
| `ig_casalfombras/DUJAfk-Dv_6` | 8/8 | `HOOK_0_2S, SHOWROOM_TRUST, VO_CLEAN_BED` | `02_anatolian_organic_house` | Recorrido ágil y sin personas por múltiples alfombras turcas y persas tradicionales extendidas y colgadas en el showroom, destacan |
| `ig_alfombras_turcas/C5EGysnumjd` | 8/8 | `HOOK_0_2S, ROOM_REVEAL_PAYOFF, VO_CLEAN_BED` | `02_anatolian_organic_house` | Montaje totalmente limpio de 9 ambientes reales decorados (salas y comedores) luciendo alfombras turcas abstractas, efecto mármol  |