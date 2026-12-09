# Gramática de Remix Cross-Video y Continuidad Cinematográfica (Anatolia Concept)

Manual técnico-creativo para combinar clips provenientes de **distintas cuentas y rodajes** (Facebook, Instagram y TikTok) en comerciales originales de nivel agencia, con fluidez absoluta, coherencia óptica y cero sensación de "collage".

---

## 1. Leyes Técnicas Inquebrantables de Framerate y Fluidez (Cero Stutter)

El error más destructivo en edición automatizada de video vertical es **ralentizar clips de 30 fps con `setpts`**. Reducir una toma de 30 fps a `0.84x` o `0.90x` sin fotogramas nativos adicionales obliga a FFmpeg a duplicar cuadros de manera asimétrica (cadencia 3-2-3-3), haciendo que un paneo suave se vea trabado **"como si fuera a 10 fps"**.

### Las 5 Reglas de Hierro de Movimiento Fluido

1. **VELOCIDAD NATIVA `1.00x` POR DEFECTO (OBLIGATORIO):** Todo clip de `24–30 fps` se edita estrictamente a `1.00x` (`speed = 1.00`). **PROHIBIDO** usar `setpts=1.10*PTS` a `setpts=1.25*PTS` sobre fuentes de 30 fps.
2. **ÚNICA EXCEPCIÓN DE CÁMARA LENTA REAL:** Solo se permite ralentizar hasta `0.50x` si `ffprobe` confirma que el archivo fuente es nativo **`>= 50 fps` o `60 fps`** (mapeo limpio 2:1 al timeline de 30 fps).
3. **PROHIBIDO `minterpolate` EN ALFOMBRAS CON TRAMA FINA:** La interpolación óptica de FFmpeg (`minterpolate`) genera deformaciones tipo "gelatina" (*warping*) sobre medallones persas, rayas geométricas y flecos. En textiles de alta textura, **siempre 1.00x nativo**. Si el clip es demasiado rápido, elige otro tramo o acorta su duración en el corte; jamás lo estires artificialmente.
4. **TIMELINE MAESTRO UNIFICADO (CFR):** Todo proyecto se conforma a **`1080x1920`, `30 fps` constantes (`CFR`), `yuv420p`, `bt709`**. Si el 100% de los clips elegidos son `60 fps` nativos, el timeline puede ser `60 fps` CFR. Nunca mezcles clips VFR (framerate variable de celular) directo a `xfade` sin normalizar primero.
5. **SOLO TRAMOS SIN CORTES INTERNOS OCULTOS:** Antes de usar cualquier subclip `[start, end]`, debe provenir de `analysis/unbroken_long_shots.json` o pasar verificación `scdet` (`threshold=12`). Un corte oculto a 0.3s del final destruye cualquier transición.

### Auditoría Obligatoria con `ffprobe` Antes de Mezclar Clips

Ejecuta esta inspección sobre cada video fuente antes del ensamble:

```powershell
ffprobe -v error -select_streams v:0 `
  -show_entries stream=width,height,r_frame_rate,avg_frame_rate,pix_fmt,color_space,color_transfer,duration `
  -of default=noprint_wrappers=1 "RUTA_DEL_VIDEO.mp4"
```

| Señal en `ffprobe` | Diagnóstico | Acción Correctiva Exacta |
| :--- | :--- | :--- |
| `r_frame_rate != avg_frame_rate` (ej. `30/1` vs `29.41`) | **VFR (Framerate variable de celular)** | Conformar a CFR antes de unir: `-vf "fps=30,setpts=PTS-STARTPTS" -vsync cfr` |
| `avg_frame_rate ≈ 24` o `25` en timeline `30` | **Riesgo de judder 3:2 en paneos** | Preferir clips `29.97/30` o `60` fps para paneos rápidos; reservar `24/25` fps para planos fijos o muy suaves |
| `avg_frame_rate >= 59.9` | **60 fps nativo (oro puro)** | Puede ir a `1.00x` ultra-nítido o a `0.50x` (`setpts=2.0*PTS,fps=30`) con suavidad real de cine |
| `color_transfer=arib-std-b67` o `smpte2084` | **HDR de iPhone (se ve lavado/gris al convertir)** | Mapear tono a SDR `bt709` (`zscale=t=linear,tonemap=hable,zscale=t=bt709:m=bt709:r=tv,format=yuv420p`) |
| Resolución menor a `720px` de ancho | **Baja resolución (FB comprimido antiguo)** | Solo permitir en planos cortos `<= 2.2s` con denoise suave (`hqdn3d=1.5:1.5:4:4`); jamás en apertura 0–2s |

---

## 2. Armonización Óptica entre Fuentes (FB + IG + TikTok = 1 Solo Rodaje)

Cuando mezclas clips de `fb_anatoliabolivia`, `ig_casalfombras` y `tt_anatolia_concept_cbba`, el ojo humano detecta que "son de distintos videos" por **cuatro saltos técnicos**, no por la decoración:
1. **Salto de luminancia media** (un clip entra sobreexpuesto y el siguiente oscuro).
2. **Salto de balance de blancos** (TikTok con luz LED fría azulada `6500K` pegado a showroom cálido `3400K`).
3. **Salto de nitidez/compresión** (TikTok sobre-enfocado vs Facebook blando con bloques de compresión).
4. **Ausencia de textura unificadora** (cada cámara tiene un ruido digital diferente).

### Pipeline de Unificación en 2 Capas (Pre-Match + Master Emulsion)

**Paso A — Medir luminancia y dominancia por clip (`signalstats`):**
```powershell
ffmpeg -v error -ss 4.0 -t 2.0 -i "CLIP.mp4" -vf "signalstats,metadata=print:file=-" -f null - | Select-String "YAVG|UAVG|VAVG" | Select-Object -First 6
```
- **Objetivo `YAVG` (brillo medio):** Unificar todos los planos del mismo comercial dentro de una banda de **±12 unidades** (ej. `95–115` en *Dark Luxury*; `125–145` en *Editorial Luminoso*).
- **Balance de blancos (`UAVG` azul-amarillo / `VAVG` rojo-verde):** Si un clip tiene `UAVG > 132` (muy azul/frío), compensar con calidez antes del grade; si `VAVG > 134` (muy magenta/naranja), enfriar ligeramente los medios.

**Paso B — Pre-normalización por plataforma fuente (antes del Master Grade):**

| Fuente Original | Defecto Típico | Filtro Pre-Match Recomendado (FFmpeg) |
| :--- | :--- | :--- |
| **Facebook (`fb_*`)** | Compresión visible, negros lavados, ligero tinte verdoso | `hqdn3d=1.5:1.5:4:4,eq=contrast=1.05:brightness=-0.01:saturation=1.04,colorbalance=gs=-0.02:gm=-0.01` |
| **TikTok (`tt_*`)** | Contraste agresivo, sobresaturación y luz LED fría (`6000–6500K`) | `eq=contrast=0.96:saturation=0.93,colorbalance=rs=0.03:bs=-0.03:rm=0.02:bm=-0.02` |
| **Instagram (`ig_*`)** | Exposición cálida alta, sombras variables entre cuentas | `eq=contrast=1.02:gamma=0.98` (ajustar `brightness` ±0.03 según `YAVG`) |

**Paso C — Capa Maestra Compartida ("Pegamento Fílmico"):**
Aplicar **exactamente el mismo** preset de `brand_references/presets/color_grades.json` (`nordic_chiaroscuro`, `zara_golden_editorial`, `ruggable_crisp_daylight`, `rh_dark_luxury`, `cctapis_gallery_rich`, `jaipur_warm_heritage`) sobre todos los clips YA pre-normalizados, cerrando con un **grano orgánico idéntico** (`noise=alls=4:allf=t+u`) y el mismo espacio de color (`format=yuv420p`, `-colorspace bt709 -color_primaries bt709 -color_trc bt709`). Ese grano compartido funde ópticamente tomas de tres teléfonos distintos como si salieran de la misma cámara.

---

## 3. Matriz de Continuidad Cross-Video (Los 4 Candados)

Para que dos clips de **videos distintos** se sientan filmados en el mismo proyecto comercial, el corte entre Clip A y Clip B debe cumplir **al menos 3 de los 4 candados** (y el Candado D siempre al 100%).

### Candado A: Escalera de Escala de Plano (Shot Scale Ladder)

**Regla de oro:** **NUNCA** cortes `Plano General (Wide) -> Plano General (Wide)` de dos habitaciones o showrooms distintos de forma directa, salvo en un montaje explícito de comparación ("3 estilos / 3 ambientes") con texto o transición barrido. El salto entre fuentes distintas se vuelve **invisible** cuando cambias de escala al menos 1–2 escalones:

```text
[1] WIDE (Arquitectura / Sala completa)
       ↓  corte limpio
[2] MEDIUM (Alfombra + mueble de referencia / esquina de sofá)
       ↓  corte limpio
[3] TACTILE MACRO (Fibra, relieve 3D, flecos, brillo de seda, mano/pie)
       ↓  corte limpio
[4] ACTION / PROOF (Desenrollado, caída de luz, borde remallado, contraste)
       ↓  corte limpio o dissolve 0.35s
[5] WIDE REVEAL (Plano hero luminoso final donde aterriza la oferta/marca)
```

| Corte Cross-Video | Veredicto | Por qué |
| :--- | :---: | :--- |
| `Wide (Fuente A)` → `Macro Fibra (Fuente B)` | **IMPECABLE** | El cerebro asume que el macro pertenece a la misma alfombra si comparten color/familia |
| `Macro (Fuente A)` → `Medium Esquina (Fuente B)` | **IMPECABLE** | Abre el espacio progresivamente sin choque arquitectónico |
| `Acción/Desenrollado (Fuente A)` → `Wide Instalado (Fuente B)` | **IMPECABLE** | Match-cut causal: la acción justifica el cambio de locación |
| `Wide Sala 1 (Fuente A)` → `Wide Sala 2 (Fuente B)` sin contexto | **PROHIBIDO** | El ojo detecta cambio abrupto de piso, paredes y luz ("collage barato") |
| `Macro (Fuente A)` → `Macro (Fuente B)` de distinta trama | **EVITAR** | Genera confusión visual; separa dos macros con un Medium o Wide |

### Candado B: Continuidad de Vector de Movimiento de Cámara

El ojo humano sigue la inercia del plano anterior durante los primeros `0.25s` del plano nuevo. Respetar el vector hace que el corte desaparezca:

- **Misma dirección = fluidez sedosa:** `Pan Izq→Der` enlaza con `Pan Izq→Der`, `Tracking lateral Izq→Der` o `Push-in` suave.
- **Contra-paneo = prohibido:** Nunca pegues `Pan Izq→Der` seguido de `Pan Der→Izq`; produce rebote visual inmediato.
- **Eje vertical coherente:** `Tilt Down` (bajando de pared/sofá hacia el suelo) enlaza perfecto con `Cenital (Top-Down)` o `Low-Angle Floor Glide` (deslizamiento rasante).
- **Regla del Corte en Movimiento (*Cut on Motion*):** Cuando un clip empieza quieto, arranca el paneo y al final frena, **corta la cola muerta**. Entra ya en movimiento y sal antes de que la cámara frene. Dos planos que mueren antes del corte se sienten torpes y lentos.
- **Plano Estático como Bisagra:** Un plano fijo seguro (1.5–2.8s) puede conectar cualquier vector entrante con cualquier vector saliente sin mareo.

### Candado C: Agrupación por Temperatura de Color y Familia de Alfombra

**Un comercial = Un Universo Visual.** No mezcles una alfombra persa roja tradicional con una nórdica gris minimalista y una mármol negro/oro en la misma pieza (salvo en un anuncio explícito de *"500+ Diseños · Liquidación"* estructurado en bloques claros).

| Universo Anatolia | Paleta Dominante | Familias de Alfombra Compatibles | Luz / Temperatura | Grade Recomendado |
| :--- | :--- | :--- | :--- | :--- |
| **U1. Dark Luxury** | Negro, carbón, crema marfil, oro champán | Mármol & Oro, Paisley negro, Seda oscura | Cálida contrastada (`3200–3800K`) | `rh_dark_luxury` |
| **U2. Lino & Calma** | Beige, arena, greige, roble miel, blanco roto | Nórdica, Pelo alto, Relieve orgánico 3D | Natural difusa cálida (`4200–5000K`) | `nordic_chiaroscuro` o `zara_golden_editorial` |
| **U3. Herencia Persa** | Carmesí, borgoña, azul marino, índigo, crudo | Persa Tabriz, Kazak, Medallón, Vintage | Cálida rica (`3600–4500K`) | `jaipur_warm_heritage` |
| **U4. Galería Anti-Beige** | Esmeralda, terracota, turquesa, ocre, rojo vivo | Abstracta de color, Patchwork, Kilim, Contemporánea | Luz limpia de alto contraste (`4800–5500K`) | `cctapis_gallery_rich` |
| **U5. Hogar Real DTC** | Neutros claros + acentos cálidos, pisos madera/porcelanato | Fácil limpieza, Hipoalergénica, Sala/Comedor/Dormitorio | Día brillante (`5000–5600K`) | `ruggable_crisp_daylight` |

### Candado D: Política Estricta de Personas (`PEOPLE POLICY LOCK` — Cero Excepciones)

Al combinar clips de múltiples cuentas, el validador de política **nunca se relaja**:

| Grupo | `people_allowed` | Cuentas Exactas en `analysis/catalog.json` | Regla en Remix Cross-Video |
| :--- | :---: | :--- | :--- |
| **BOLIVIA (`PEOPLE_OK`)** | `true` | `fb_anatoliabolivia`, `fb_AnatoliaconceptSC`, `fb_anatoliaconcept_lp`, `ig_anatolia_santacruz`, `ig_anatoliaconcept_cbba`, `ig_anatoliaconcept_lapaz`, `tt_anatolia_concept_cbba`, `tt_anatoliaconcept_s` | **100% permitido con o sin personas** (presentadores, manos desenrollando, clientes, equipo en tienda). |
| **EXTERNAS / PERÚ (`NO_PEOPLE`)** | `false` | `ig_casalfombras`, `ig_alfombras_turcas`, `ig_mundo_de_alfombras`, `tt_anatoliaconcept` *(Lima-Perú)* | **CERO PERSONAS** (ni rostro, ni silueta, ni mano, ni pie). Solo subclips verificados `has_people: false` con **margen de seguridad de `±0.4s`** respecto a cualquier fotograma marcado con personas. **NUNCA** tocar `BLOCKED_HAS_PEOPLE`. |

**Regla de Mezcla Segura:** Puedes abrir con una mano o persona desenrollando de `tt_anatolia_concept_cbba` (`PEOPLE_OK`) y cortar a un macro puro de textura de `ig_casalfombras` (`NO_PEOPLE`, `has_people: false`) y cerrar con una sala boliviana de `fb_anatoliabolivia` (`PEOPLE_OK`). **Al revés — jamás.**

---

## 4. Las 6 Estructuras Probadas de Remix Cross-Video

Todas operan a **`1.00x` nativo**, combinan 2 a 4 videos fuente del **mismo Universo Visual** y evitan tanto el caos de cortes fijos cada 2.0s como la monotonía soporífera de planos de 6–7s.

### Estructura 1: Ritmo Acordeón Comercial (*"The Accordion Cut"*) — `16.3s` · 6 clips
*La columna vertebral más versátil para anuncios con oferta o beneficio claro. Alterna compresión (impacto) y expansión (deseo).*

| Beat | Tiempo | Dur | Escala | Vector Cámara | Transición | Rol Narrativo / Texto |
| :-: | :---: | :-: | :--- | :--- | :--- | :--- |
| **1** | `0.0–1.8s` | `1.8s` | **Action / Macro** | Movimiento activo ya iniciado | — | **Hook visual** (sin texto hasta `0.4s` o 3 palabras máx.) |
| **2** | `1.8–4.8s` | `3.0s` | **Wide Establish** | Paneo lento lateral | `cut` al beat | Establece el espacio y la promesa principal |
| **3** | `4.8–6.8s` | `2.0s` | **Tactile Macro** | Acercamiento rasante / cenital | `cut` seco | Prueba táctil: textura, densidad, seda o facilidad de limpieza |
| **4** | `6.8–10.0s` | `3.2s` | **Medium Proof** | Mismo vector lateral / diagonal | `cut` en acción | Prueba en contexto real (borde con sofá/mesa, caída natural) |
| **5** | `10.0–12.8s` | `2.8s` | **Wide Reveal** | Retirada o plano hero luminoso | `dissolve 0.35s` | Clímax aspiracional: el espacio transformado |
| **6** | `12.8–16.3s` | `3.5s` | **Hero Calm / Dark Scrim** | Suave o casi fijo | `dissolve 0.40s` | **Oferta limpia** (`jaipur_sale` o `ruggable_stack`) + 3 ciudades |

### Estructura 2: Antes / Después de Alto CTR (*"Room Flip Punch"*) — `14.5s` · 5 clips
*Diseñada para Meta Ads de conversión directa (30–50% OFF, 2x1, Renovación de Sala).*

| Beat | Tiempo | Dur | Escala | Vector Cámara | Transición | Rol Narrativo / Texto |
| :-: | :---: | :-: | :--- | :--- | :--- | :--- |
| **1** | `0.0–1.5s` | `1.5s` | **Wide Piso Frío / Rollo** | Estático o push corto | — | Tensión inicial: *"Tu sala pide textura"* |
| **2** | `1.5–3.7s` | `2.2s` | **Action Desenrollado** (`PEOPLE_OK` si hay mano) | Movimiento hacia adelante | `cut` en acción | El gesto físico de transformación |
| **3** | `3.7–7.0s` | `3.3s` | **Wide Sala Vestida** | Paneo estable luminoso | `cut` al golpe del beat | Revelación inmediata del cambio espacial |
| **4** | `7.0–9.5s` | `2.5s` | **Tactile Macro** | Rasante al piso | `cut` seco | Argumento racional: *"Hipoalergénica · Fácil limpieza"* |
| **5** | `9.5–14.5s` | `5.0s` | **Wide Hero → Scrim Oferta** | Movimiento muy sutil | `dissolve 0.35s` | 2.0s producto + 3.0s oferta con autoridad y CTA |

### Estructura 3: Editorial de 4 Movimientos (*"Quiet Authority Remix"*) — `19.5s` · 4 clips
*Lujo silencioso CON pulso (corrige el error de los planos muertos de 7s). Ideal para Mármol & Oro y Colecciones Premium.*

| Beat | Tiempo | Dur | Escala | Vector Cámara | Transición | Rol Narrativo / Texto |
| :-: | :---: | :-: | :--- | :--- | :--- | :--- |
| **1** | `0.0–2.4s` | `2.4s` | **Detail / Corner** | Deslizamiento suave | — | Respiro visual limpio `0.0–0.8s` → entra micro-marca |
| **2** | `2.4–7.0s` | `4.6s` | **Wide Architectural** | Paneo continuo sin freno | `dissolve 0.40s` | Frase 1 editorial (5–7 palabras) en tercio inferior |
| **3** | `7.0–10.5s` | `3.5s` | **Tactile Macro Seda/Relieve** | Tilt suave o cenital | `cut` limpio al pulso | Frase 2 sensorial (contraste de textura y luz) |
| **4** | `10.5–15.7s` | `5.2s` | **Wide Reveal Hero** | Estabilizado majestuoso | `dissolve 0.45s` | Protagonismo absoluto de la pieza |
| **Cierre** | `15.7–19.5s` | `3.8s` | **Continuación con scrim oscuro** | — | `fade` tipográfico | Firma `ANATOLIA CONCEPT` + `Cochabamba · Santa Cruz · La Paz` |

### Estructura 4: Triada de Colección (*"3 Spaces, 1 Signature"*) — `15.0s` · 6 clips
*Perfecta para mostrar variedad de catálogo usando 3–4 videos distintos sin desorden.*

| Beat | Tiempo | Dur | Escala | Vector Cámara | Transición | Rol Narrativo / Texto |
| :-: | :---: | :-: | :--- | :--- | :--- | :--- |
| **1** | `0.0–1.6s` | `1.6s` | **Action / Cascada de alfombras** | Push-in rápido limpio | — | Titular de colección (ej. *"NUEVA COLECCIÓN"*) |
| **2** | `1.6–3.8s` | `2.2s` | **Wide Sala (Espacio 1)** | Pan Izq→Der | `smoothleft 0.25s` | Etiqueta mínima: `01 · SALA` |
| **3** | `3.8–6.0s` | `2.2s` | **Wide Comedor (Espacio 2)** | Pan Izq→Der (mismo vector) | `smoothleft 0.25s` | Etiqueta mínima: `02 · COMEDOR` |
| **4** | `6.0–8.2s` | `2.2s` | **Wide Dormitorio (Espacio 3)** | Pan Izq→Der (mismo vector) | `smoothleft 0.25s` | Etiqueta mínima: `03 · DORMITORIO` |
| **5** | `8.2–11.0s` | `2.8s` | **Tactile Macro Unificador** | Rasante al piso | `cut` al beat | Beneficio transversal (*"Más de 500 diseños en stock"*) |
| **6** | `11.0–15.0s` | `4.0s` | **Wide Hero + Placa Oferta** | Fijo o micro-paneo | `dissolve 0.35s` | Oferta + CTA limpio |

### Estructura 5: Espina Dorsal de Voz en Off (*"Commercial VO Spine"*) — `22.0s` · 7 clips
*Diseñada para comerciales con locución profesional (ElevenLabs / locutor humano). Cada corte aterriza en el cambio de cláusula hablada.*

| Beat | Tiempo | Dur | Escala | Transición | Guion / Función de la Voz en Off |
| :-: | :---: | :-: | :--- | :--- | :--- |
| **1** | `0.0–2.0s` | `2.0s` | **Macro o Action Hook** | — | **Gancho hablado (6–8 palabras):** detiene el scroll |
| **2** | `2.0–5.5s` | `3.5s` | **Wide Establish** | `cut` limpio | **Deseo / Promesa:** qué transforma esta alfombra en tu hogar |
| **3** | `5.5–7.7s` | `2.2s` | **Medium Detalle 1** | `cut` al fraseo | **Prueba 1:** origen turco / densidad del tejido |
| **4** | `7.7–10.3s` | `2.6s` | **Macro Textura 2** | `cut` al fraseo | **Prueba 2:** suavidad, fácil limpieza o resistencia |
| **5** | `10.3–12.7s` | `2.4s` | **Medium Contexto 3** | `cut` al fraseo | **Prueba 3:** variedad de medidas o corte a medida |
| **6** | `12.7–17.0s` | `4.3s` | **Wide Hero Reveal** | `dissolve 0.35s` | **Clímax emocional + puente a la oferta** |
| **7** | `17.0–22.0s` | `5.0s` | **Hero / Showroom + Oferta** | `dissolve 0.40s` | **Oferta exacta + CTA:** *"Hasta 40% OFF en Cochabamba, Santa Cruz y La Paz"* |

### Estructura 6: Oficio + Deseo (*"Heritage to Living Room"*) — `26.5s` · 7 clips
*Para justificar ticket medio/alto sin descuentos agresivos, combinando planos de taller/artesanía con salas terminadas.*

| Beat | Tiempo | Dur | Escala | Vector Cámara | Transición | Rol Narrativo |
| :-: | :---: | :-: | :--- | :--- | :--- | :--- |
| **1** | `0.0–2.5s` | `2.5s` | **Macro Artesanía / Lavado / Corte** | Estático o push lento | — | Apertura cruda documental (autoridad inmediata) |
| **2** | `2.5–6.5s` | `4.0s` | **Medium Proceso / Borde / Fleco** | Seguimiento suave | `cut` limpio | *"Detrás de cada pieza hay oficio real"* |
| **3** | `6.5–9.0s` | `2.5s` | **Macro Fibra Limpia / Brillo** | Cenital o rasante | `cut` en acción | Puente táctil (taller → hogar) |
| **4** | `9.0–13.5s` | `4.5s` | **Wide Sala Contemporánea** | Paneo arquitectónico | `fadeblack 0.35s` | Contraste: el oficio aterriza en arquitectura moderna |
| **5** | `13.5–16.5s` | `3.0s` | **Medium Relación con Muebles** | Mismo vector | `cut` limpio | Detalle de proporción y calidez |
| **6** | `16.5–21.5s` | `5.0s` | **Wide Reveal Final** | Movimiento sereno | `dissolve 0.45s` | Respiro aspiracional completo |
| **7** | `21.5–26.5s` | `5.0s` | **Cierre Editorial** | Fijo elegante | `dissolve 0.50s` | Firma `ANATOLIA CONCEPT` + invitación showroom |

---

## 5. Checklist Pre-Render de 30 Segundos (Control de Calidad Cross-Video)

Antes de lanzar FFmpeg, verifica estos 6 puntos sin excepción:
- [ ] **0% slowdown artificial:** Todos los clips `24–30 fps` están en `speed = 1.00x`.
- [ ] **0 cortes internos ocultos:** Todos los rangos provienen de `unbroken_long_shots.json` o pasaron `scdet`.
- [ ] **Escala alternada:** No hay dos `Wide` de locaciones distintas pegados sin intención comparativa explícita.
- [ ] **Exposición/WB armonizados:** Ningún clip salta bruscamente de luz azul fría a luz amarilla cálida; todos comparten Master Grade + grano.
- [ ] **Candado de Personas:** 0% rostros/manos/pies provenientes de `ig_casalfombras`, `ig_alfombras_turcas`, `ig_mundo_de_alfombras` o `tt_anatoliaconcept`.
- [ ] **Ritmo vivo:** Ningún comercial repite la misma duración exacta en todos los planos (hay variación real entre golpes cortos `1.5–2.2s` y respiraciones `3.0–5.0s`).
