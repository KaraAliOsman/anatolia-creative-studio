# Índice Maestro de Descripciones y Contexto de Videos (1815 Videos Únicos)

Cada uno de los **621 videos únicos** tiene ahora un dossier completo de contexto que une:
1. **Descripción visual detallada** (análisis cuadro por cuadro + tramos utilizables con timestamps exactos).
2. **Contexto original de publicación** (texto/caption real de Facebook, Instagram o TikTok, ciudad/sucursal, fecha, vistas y likes).
3. **Inteligencia de edición para agentes IA creativos** (`remix_roles`, `campaign_uses`, `voiceover_fit`, `offer_overlay_safe`, `unbroken_shots`, `slowmo_allowed`, playlists recomendadas y color grade).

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
- **Con caption/contexto social original:** 1814/1815
- **Con métricas orgánicas (vistas/likes):** 1795/1815
- **Compatibilidad con Voz en Off / Ofertas:** {'CAUTION_BURNED_TEXT': 852, 'IDEAL_CLEAN_BROLL': 369, 'CAUTION_PROMO_GRAPHICS': 122, 'USABLE_WITH_TRIM_VO_SAFE': 106, 'BLOCKED_POLICY': 70, 'BOLIVIA_PRESENTER_AUDIO': 58, 'USABLE_BROLL_STANDARD': 238}
- **Roles de Remix disponibles:** {'TEXTURE_MACRO_PROOF': 569, 'ROOM_REVEAL_PAYOFF': 476, 'HOOK_0_2S': 319, 'VO_CLEAN_BED': 472, 'OFFER_BACKDROP': 273, 'CATALOG_VARIETY': 59, 'UNBROKEN_LONG_TAKE': 102, 'SHOWROOM_TRUST': 257, 'UNROLL_ACTION': 107, 'PROMO_REFERENCE_ONLY': 122, 'CRAFT_AUTHORITY': 53, 'LIFESTYLE_MOTION': 44, 'SECONDARY_CUTAWAY': 18, 'PRESENTER_PITCH': 58, 'BLOCKED_DO_NOT_USE': 52}

## Archivos Maestros de Descripciones
- JSON maestro completo (621 videos): `c:\Users\alios\Downloads\anatolia_video_factory\analysis\video_descriptions_master.json`
- Catálogos legibles por cuenta (12 `.md`): `c:\Users\alios\Downloads\anatolia_video_factory\analysis\video_descriptions_by_account\`

## Top 15 Videos Más Virales (Contexto Orgánico Comprobado)
| Video Key | Vistas | Categoría | Política | Resumen y Contexto Rápido |
| :--- | :---: | :--- | :--- | :--- |
| `tt_casalfombras/7423868337643441414` | 173,800 | `texture_macro` | `USABLE_CLEAN_NO_PEOPLE` | Detalle Macro de Textura y Tejido (Externa / Perú (SOLO PRODUCTO)): Video de exhibición de alfombras turcas y residenciales con alta calidad de t |
| `tt_anatoliaconcept/7493242272729894150` | 145,500 | `showroom_tour` | `USABLE_TRIM_ONLY_NO_PEOPLE` | Recorrido por Showroom / Tienda (Externa / Lima-Perú (SOLO PRODUCTO)): Recorrido en 1080x1920 por alfombras persas y artesanales en showroom. |
| `fb_anatoliaconcept_lp/777976511066008` | 124,416 | `promo_flyer_motion` | `USABLE_FULL` | Pieza Promocional / Flyer Animado (La Paz, Bolivia): Anuncio de 64,5 s en vertical (720x1280) de la marca Homeva (página hermana, no Anatolia). |
| `tt_anatoliaconcept/7421292713796029701` | 123,600 | `showroom_tour` | `USABLE_TRIM_ONLY_NO_PEOPLE` | Recorrido por Showroom / Tienda (Externa / Lima-Perú (SOLO PRODUCTO)): Comienza en la fachada con un presentador frente al letrero de 40% de desc |
| `tt_casalfombras/7368631909011803397` | 72,800 | `showroom_tour` | `USABLE_CLEAN_NO_PEOPLE` | Recorrido por Showroom / Tienda (Externa / Perú (SOLO PRODUCTO)): Presentación extendida de todo el inventario al por mayor y menor. |
| `tt_anatoliaconcept/7415711140723854598` | 71,600 | `showroom_tour` | `USABLE_TRIM_ONLY_NO_PEOPLE` | Recorrido por Showroom / Tienda (Externa / Lima-Perú (SOLO PRODUCTO)): Presentador en frame 2 y una figura lejana en frame 9 (revisar): personas  |
| `tt_casalfombras/7341245809893133574` | 70,700 | `unrolling_action` | `USABLE_TRIM_ONLY_NO_PEOPLE` | Acción de Desenrollado de Alfombra (Externa / Perú (SOLO PRODUCTO)): Medición y corte de alfombra sintética naranja. |
| `fb_anatoliabolivia/720896931082370` | 61,200 | `presenter_pitch` | `USABLE_FULL` | Presentador / Asesoría a Cámara (Cochabamba / Bolivia): Promoción navideña con presentadora vestida de verde y gorro de Papá Noel en el showroom  |
| `fb_anatoliabolivia/2491647214667469` | 54,778 | `living_room_reveal` | `USABLE_FULL` | Revelación de Sala / Living (Cochabamba / Bolivia): Compilación en alta resolución (1440x2560) de nueve tomas limpias sin texto ni personas mostr |
| `tt_anatoliaconcept/7413529933999295750` | 36,000 | `showroom_tour` | `USABLE_TRIM_ONLY_NO_PEOPLE` | Recorrido por Showroom / Tienda (Externa / Lima-Perú (SOLO PRODUCTO)): Tour de showroom con presentador (frames 1-3) y un hombre desplegando alfo |
| `tt_anatoliaconcept/7419475114498084102` | 35,600 | `showroom_tour` | `USABLE_CLEAN_NO_PEOPLE` | Recorrido por Showroom / Tienda (Externa / Lima-Perú (SOLO PRODUCTO)): Recorrido amplio por el showroom sin personas, mostrando una alfombra pers |
| `fb_anatoliabolivia/1496482475608354` | 30,617 | `living_room_reveal` | `USABLE_FULL` | Revelación de Sala / Living (Cochabamba / Bolivia): Excelente B-roll limpio sin texto superpuesto ni personas; abre con vitrina de tienda (50% de |
| `fb_AnatoliaconceptSC/1841343224312333` | 28,809 | `unrolling_action` | `USABLE_FULL` | Acción de Desenrollado de Alfombra (Santa Cruz, Bolivia): Demostración de alfombras de pasillo (0.80x1.50 m) en showroom: inicia con rollos y tít |
| `fb_anatoliaconcept_lp/1194989941841285` | 27,412 | `lifestyle_walk` | `USABLE_FULL` | Estilo de Vida / Pisada / Ambiente (La Paz, Bolivia): Pieza mixta de 43,7 s (1080x1920). |
| `fb_anatoliabolivia/1284319693448532` | 25,194 | `presenter_pitch` | `USABLE_FULL` | Presentador / Asesoría a Cámara (Cochabamba / Bolivia): Video promocional en alta definición de Black Friday en tienda donde una presentadora mue |

## Top 20 Clips Limpios sin Texto Incrustado (`Q>=8`)
| Video Key | Q/H | Dur / FPS | Resumen |
| :--- | :---: | :---: | :--- |
| `tt_anatoliaconcept/7092049280285887750` | 9/9 | 9.34s @ 59.9fps | paneo de textura cercana hacia sala de estar moderna en Lima. |
| `tt_anatoliaconcept/7463957926353374470` | 9/9 | 17.87s @ 30.0fps | Tomas cinematográficas de una alfombra vintage roja y azul sobre escalinatas palaciegas; alterna escenas con modelo vestida de morado y plan |
| `tt_anatoliaconcept/7455422131111873798` | 9/9 | 7.47s @ 30.0fps | Montaje dinámico (aspecto IA) de interiores maximalistas en rojo carmesí y verde esmeralda con alfombras persas y corredor de escalera. Tota |
| `tt_anatoliaconcept_s/7634302155180018965` | 9/9 | 9.87s @ 30.0fps | Cercanos detalles de texturas en alfombra turca roja bajo comedor y transición rápida a sala moderna con alfombra geométrica. |
| `local_bolivia_03videos/loc_af04ea79ed57` | 9/9 | 12.5s @ 30.0fps | Despliegue de alfombra moderna en sala de estar con diseño sofisticado. |
| `ig_anatolia_santacruz/DchOCM2J4vE` | 9/9 | 9.63s @ 30.0fps | Transición creativa desde el showroom donde se lanza una alfombra enrollada hacia un dormitorio moderno y elegante con la pieza beige de lín |
| `ig_casalfombras/DY0A2YFtF7B` | 9/9 | 13.8s @ 30.0fps | Excelente clip en 1080x1920 sin texto incrustado. El tramo #2-#12 muestra detalles limpios y desenrollados fluidos sobre piso parquet sin na |
| `ig_casalfombras/DgqlsCEN9w5` | 9/9 | 28.83s @ 30.0fps | Solo aparece una mano/antebrazo desenrollando la muestra en #1; de #2 a #9 brinda un excelente tramo continuo sin personas comparando cinco  |
| `tt_anatoliaconcept_s/7665460666798509332` | 9/8 | 20.13s @ 30.0fps | Video en alta resolución desenrollando una alfombra turca rosa viejo y crema en tienda, seguido de planos cenitales limpios del patrón flora |
| `tt_anatoliaconcept_s/7614531495931153684` | 9/8 | 8.83s @ 30.0fps | Sala lujosa con mesa de centro de vidrio, sillones blancos y azules sobre una alfombra turca de diseño clásico sofisticado. |
| `tt_anatoliaconcept_s/7637924755328273684` | 9/8 | 10.83s @ 30.0fps | Paneo fluido y limpio en sala moderna destacando una amplia alfombra gris y crema con sutiles acentos cálidos, sin personas ni texto superpu |
| `fb_AnatoliaconceptSC/1649910816557600` | 9/8 | 13.3s @ 30.0fps | Inicio con plano detalle de alfombra beige de líneas geométricas marrones que se abre hacia una sala elegante de sofás curvos crema y piso d |
| `local_bolivia_03videos/loc_02d607a64b04` | 9/8 | 10.31s @ 30.0fps | Presentación de sala moderna con sofá blanco y alfombra turca, resaltando cómo redefine el ambiente. |
| `local_bolivia_03videos/loc_2b752a6e88e6` | 9/8 | 24.0s @ 30.0fps | Un hombre despliega una elegante alfombra turca en una sala moderna, elevando instantáneamente el diseño interior. |
| `local_bolivia_03videos/loc_4c8cf88d9335` | 9/8 | 14.43s @ 30.0fps | Demostración de instalación de alfombra en dormitorio, destacando cómo envuelve y eleva el espacio. |
| `ig_casalfombras/DAorgRsSFRE` | 9/8 | 7.68s @ 30.0fps | Comedor elegante con alfombra redonda texturizada. |
| `ig_casalfombras/DGT_VelOMiW` | 9/8 | 27.07s @ 30.0fps | Recorrido por sala moderna con alfombra de diseño neutro. |
| `ig_casalfombras/DIAAQrRO1jX` | 9/8 | 38.03s @ 30.0fps | Sala amplia con alfombra estilo mármol en tonos grises. |
| `ig_casalfombras/DJm_s8ES3Xe` | 9/8 | 22.0s @ 30.0fps | Decoración de sala moderna con alfombra texturizada. |
| `ig_casalfombras/DKM5LP1tdVS` | 9/8 | 19.13s @ 30.0fps | Sala moderna con sofá curvo y alfombra abstracta gris. |