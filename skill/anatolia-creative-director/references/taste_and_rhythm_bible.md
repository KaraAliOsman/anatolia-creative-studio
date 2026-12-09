# Biblia de Buen Gusto, Ritmo Dinámico y Dirección Musical (Anatolia Concept)

Manifiesto operativo de dirección creativa para que **cada pieza de Anatolia Concept se sienta como un comercial de agencia internacional** (Nordic Knots, Ruggable, Jaipur Rugs, Zara Home, Jacquemus, Loewe) — tanto en campañas de imagen como en anuncios de descuentos y voz en off.

> **Principio Rector:** El lujo moderno **no grita, pero jamás aburre**.
> - Un montaje frenético de cortes cada 2s con *whooshes* constantes y cajas rojas chillonas **abarata la marca**.
> - Un montaje plano de 4 paneos lentos de 6.5s con piano triste y `setpts` trabado **duerme a la audiencia y destruye la retención**.
> - **El Alto Gusto vive en el contraste rítmico intencional**, la fluidez nativa (`1.00x`), la música con pulso sofisticado y la contención tipográfica.

---

## 1. Checklist Lado a Lado: ALTO GUSTO (Nivel Agencia) vs. BARATO / AMATEUR

Usa esta matriz como auditoría obligatoria antes de aprobar cualquier guion, diseño o render.

| Dimensión | ALTO GUSTO (Anatolia Concept Tier-1) | BARATO / AMATEUR (Rechazo Inmediato) |
| :--- | :--- | :--- |
| **1. Tipografía y Ofertas** | Sistemas aprobados (`jaipur_sale`, `ruggable_stack`, `nordic_gold`, `zara_story`, `cctapis_craft`). Máximo 2 fuentes emparejadas. Degradado inferior suave (`y=1100..1920`) que deja el 60% superior intacto. Tracking aireado en micro-etiquetas (`0.18–0.32em`). | Estrellas explosivas (*starbursts*), cajas amarillo neón o rojo chillón saturado, bordes gruesos negros, sombras duras desplazadas, 4 tipografías distintas, texto pisando el medallón de la alfombra o invadiendo la UI de Reels (`y<240` o `y>1520`). |
| **2. Movimiento y Framerate** | `1.00x` nativo sedoso en `30/60 fps` CFR. Movimiento motivado que entra y sale en inercia (*cut on motion*). Variación real de longitudes de plano (acordeón). | Slow-motion falso con `setpts` en clips 30fps (se traba como "10 fps"). Zoom artificial tipo PowerPoint sobre planos muertos. Paneos estáticos eternos de 6–7s sin progresión visual. |
| **3. Música y Diseño Sonoro** | Pistas con **pulso elegante y textura moderna** de `music_library_pro/` entrando en su `best_start_sec`. Ducking limpio bajo voz en off (`-14 a -18 dB` relativos). Máximo 1–2 micro-SFX táctiles sutiles por pieza (o 0 en editorial puro). | Piano triste/depresivo de funeral (*sad piano*), ukelele corporativo con aplausos (*corporate happy*), música épica de tráiler de Hollywood, *whoosh* en cada corte como plantilla gratis de CapCut, música compitiendo con la voz. |
| **4. Transiciones** | Corte seco al beat (`cut`) cuando hay cambio de escala (`Wide → Macro`). Disolvencia sobria (`dissolve`, `0.30–0.45s`) en lujo. `smoothleft 0.25s` solo para comparativas. `fadeblack 0.35s` entre actos documentales. | Giros 3D, corazones, zoom-glitch agresivo, destellos blancos de discoteca, disolvencias eternas (`>0.8s`) que generan imagen fantasma sucia entre dos alfombras distintas. |
| **5. Color y Luz** | Un solo Universo Visual por pieza. Pre-normalización de balance de blancos entre FB/IG/TikTok + Master Grade compartido (`color_grades.json`) + grano fino común (`noise=alls=4`). Blancos cremosos o limpios, negros profundos sin empastar la trama. | Pegar un clip azul frío `6500K` junto a uno naranja `3200K` sin corregir. Saturación radiactiva que vuelve irreal el rojo persa. Videos HDR de iPhone sin tonemapping (aspecto gris lavado). |
| **6. Encuadre y Composición** | La alfombra respira como protagonista absoluta. Horizontes nivelados. Alternancia consciente de distancias (General ↔ Medio ↔ Macro). Cero personas en las 4 cuentas `NO_PEOPLE`. | Repetir 4 planos generales seguidos desde la misma altura de pecho. Cortar cabezas o bordes de forma accidental. Dejar 1.5s de cámara acomodándose antes de enfocar la alfombra. |
| **7. Copy y Oferta** | Frases cortas, concretas y con autoridad (**4–8 palabras por placa**). Descuentos con dignidad: `"HASTA 50% OFF  \|  STOCK LIMITADO"` o `"2+ ALFOMBRAS · 15% OFF"`. Cero signos de exclamación innecesarios. | Copy desesperado: `"¡¡¡NO TE LO PIERDAS SÚPER MEGA LIQUIDACIÓN HOY!!!"`. Párrafos de 18 palabras imposibles de leer en 3 segundos. Promesas genéricas sin prueba visual en pantalla. |

---

## 2. Curvas de Ritmo Dinámico para 5 Objetivos de Anuncio (Cero Monotonía)

**Regla Anti-Monotonía:** Jamás construyas un comercial donde todos los planos duren lo mismo (`2.0 / 2.0 / 2.0 / 2.0` = robot frenético; `6.0 / 6.0 / 6.0` = somnífero). Todo buen editor diseña una **curva de energía** según el objetivo de negocio:

---

### Curva 1: `15s Offer Punch` *(Descuento Directo · 30–50% OFF · 2x1 · Liquidación)*
**Meta:** Detener el scroll en 1.5s, despertar deseo táctil y aterrizar una oferta irresistible con estética de lujo (estilo **Jaipur Rugs SALE** / **Ruggable**).

```text
Energía:  [ALTA]  →  [MEDIA]   →  [ALTA/TÁCTIL]  →  [CLÍMAX]   →  [AUTORIDAD CALMA]
Duración:  1.5s   →   2.8s     →   1.7s + 2.0s   →    3.0s     →       4.0s
Plano:    Action  →   Wide     →  Macro + Medium →  Wide Hero  →   Placa Oferta Limpia
```

- **Total:** `15.0s` (6 clips).
- **Regla anti-monotonía:** Abre rápido (`1.5s`), respira (`2.8s`), acelera en doble prueba (`1.7s + 2.0s`) y **frena a propósito** en los últimos `4.0s` para que el descuento se lea con total claridad y estatus.
- **Stack recomendado:** `--grade ruggable_crisp_daylight` o `rh_dark_luxury` | `--overlay jaipur_sale` o `ruggable_stack` | Playlist `07_dtc_commercial_groove` o `01_fashion_house_runway` | Voz opcional (directa, 2 frases + CTA).

---

### Curva 2: `22s Voiceover Commercial` *(Comercial Principal con Locución · Meta / TikTok Ads)*
**Meta:** Convertir audiencia fría con argumento completo (problema → deseo → 3 pruebas visuales → oferta + 3 ciudades de Bolivia).

```text
Energía:  [GANCHO] → [RESPIRA] → [PRUEBA x3 EN ESCALERA] → [REVEAL] → [OFERTA + CTA]
Duración:   2.0s   →   3.5s    →   2.2s → 2.6s → 2.4s    →   4.3s   →     5.0s
Voz VO:   Hook 1   → Promesa   →  Benef.1 / 2 / 3        →  Clímax  → Oferta + Ciudades
```

- **Total:** `22.0s` (7 clips).
- **Regla anti-monotonía:** La voz guía la estructura, pero el video **nunca espera pasivo**: cuando la locución enumera beneficios (`5.5s–12.7s`), el montaje aprieta a 3 planos contrastados (`Medium → Macro → Medium`) y luego se abre en un `Wide Reveal` de `4.3s` para que el espectador *sienta* la recompensa antes de escuchar el descuento.
- **Stack recomendado:** `--grade zara_golden_editorial` o `ruggable_crisp_daylight` | Subtítulos limpios abajo + cierre `ruggable_stack` o `jaipur_sale` | Playlist `03_editorial_neosoul_rhodes` (voz cálida) o `07_dtc_commercial_groove` (oferta enérgica).

---

### Curva 3: `18s Quiet Luxury Editorial` *(Lanzamiento · Mármol & Oro · Ticket Alto)*
**Meta:** Proyectar deseo aspiracional, diseño de interiores y alto ticket **sin caer en lentitud dormilona**.

```text
Energía:  [INTRIGA] → [EXPANSIÓN] → [PULSO TÁCTIL] → [MAJESTAD] → [FIRMA SERENA]
Duración:   2.4s    →    4.2s     →     2.8s       →    5.0s    →     3.6s
Plano:     Corner   →    Wide     →    Macro       →  Wide Hero →   Endcard Scrim
```

- **Total:** `18.0s` (4 clips + cierre integrado sobre el 4to plano).
- **Regla anti-monotonía:** Ningún plano pasa de `5.0s` y el corte del centro (`2.8s` Macro) **rompe la hipnosis** con un detalle brillante de seda/relieve antes del reveal final. La música **DEBE tener pulso rítmico sutil** (jamás drone inmóvil ni piano lento sin ritmo).
- **Stack recomendado:** `--grade rh_dark_luxury` o `nordic_chiaroscuro` | `--overlay nordic_gold` o `zara_story` | Playlist `04_dark_luxury_minimal_pulse`, `01_fashion_house_runway` o `05_modern_cinematic_pulse` | Sin voz (o 1 frase minimalista susurrada).

---

### Curva 4: `12s Viral Pattern-Interrupt` *(Alcance Orgánico · Outdoor · Anti-Beige · Loop)*
**Meta:** Maximizar tasa de retención >100% (replays en loop) y guardados en Reels/TikTok orgánicos.

```text
Energía:  [SHOCK 0s] → [CONFIRMACIÓN] → [CADENCIA RÁPIDA] → [REMATE + LOOP]
Duración:    1.4s    →     2.4s       →  1.6s → 1.8s → 1.8s →     3.0s
Plano:    Outdoor/Act →   Wide        → Macro / Color / Det → Hero (conecta a 0.0s)
```

- **Total:** `12.0s` (6 clips).
- **Regla anti-monotonía:** El frame 1 (`0.0s`) ya es el choque visual (alfombra en playa/palacio, lanzamiento de rollo, color carmesí rompiendo un cuarto neutro). Sin fades largos; todo corta al beat con cortes secos (`cut`). El último plano termina en un ángulo o movimiento que invita a volver a ver el segundo 0.
- **Stack recomendado:** `--grade cctapis_gallery_rich` o `zara_golden_editorial` | `--overlay cctapis_craft` o `none` + 1 micro-titular | Playlist `02_anatolian_organic_house` o `06_french_bossa_chic`.

---

### Curva 5: `28s Storytelling / Craft` *(Artesanía · Lavado · Corte a Medida · Autoridad de Marca)*
**Meta:** Diferenciar a Anatolia Concept de vendedores genéricos demostrando origen, oficio y precisión artesanal.

```text
Acto I — ORIGEN (0–8.5s):      2.5s Macro oficio → 3.5s Medium taller → 2.5s Detalle manos/fibra
Acto II — TRANSICIÓN (8.5–18s): 0.35s fadeblack → 4.2s Wide sala → 2.3s Macro relieve → 3.0s Medium uso real
Acto III — LEGADO (18–28s):     5.0s Wide reveal luminoso → 5.0s Cierre editorial + 3 ciudades
```

- **Total:** `28.0s` (7 clips).
- **Regla anti-monotonía:** Cambia deliberadamente de textura rítmica entre actos: **Acto I** es crudo y táctil, el **`fadeblack 0.35s`** limpia el paladar visual, **Acto II** acelera al mostrar el contraste del oficio dentro de un hogar boliviano moderno, y **Acto III** desacelera con elegancia para cerrar con peso de marca.
- **Stack recomendado:** `--grade jaipur_warm_heritage` o `cctapis_gallery_rich` | `--overlay cctapis_craft` (subtítulo cine amarillo `#F2CA56` o crema) | Playlist `02_anatolian_organic_house` o `05_modern_cinematic_pulse` | Voz documental íntima o texto capítulo.

---

## 3. Criterios de Selección y Rechazo Musical (`music_library_pro/`)

La música determina **el 50% del estatus percibido** de un video de lujo. Una gran edición con música amateur se percibe barata al instante.

### Mapa Operativo de las 8 Playlists de Alto Gusto (`music_library_pro/`)

Todas las pistas están catalogadas en `c:\Users\alios\Downloads\anatolia_video_factory\music_library_pro\music_catalog.json` con métricas exactas de `est_bpm`, `groove_score`, `brightness_hz` y `best_start_sec`.

| # | Carpeta en `music_library_pro/` | Sonido y Referencia | BPM Objetivo | Ideal Para | Compatibilidad Voz en Off |
| :-: | :--- | :--- | :---: | :--- | :--- |
| **01** | `01_fashion_house_runway` | Luxury Deep House (*Vogue · AD · Nordic Knots*) | `118–124` | Tours dinámicos de salas, lanzamientos modernos, triada 3 ambientes | **Alta** (pulso limpio con ducking) |
| **02** | `02_anatolian_organic_house` | Organic House Turco & Groove Estambul (*Beni · Jaipur · Anatolia*) | `108–120` | Identidad turca moderna (cero aburrida), artesanía, Anti-Beige, Persas | **Muy Alta** (identidad propia de marca) |
| **03** | `03_editorial_neosoul_rhodes` | Neo-Soul & Rhodes Cálido (*Zara Home · McGee · Aesop*) | `80–96` | **#1 PARA VOZ EN OFF PUBLICITARIA**, hogar real, dormitorios, asesoría | **10/10** (deja libre el espectro vocal) |
| **04** | `04_dark_luxury_minimal_pulse` | Electrónica Minimal Oscura CON Pulso (*RH · B&O · Loewe*) | `105–122` | Mármol & Oro, alfombras negras paisley, macros de lujo con actitud | **Alta** (ideal con voz grave/sobria) |
| **05** | `05_modern_cinematic_pulse` | Piano y Cuerdas Contemporáneas CON Pulso (*Nanimarquina · Doc*) | `90–118` | Storytelling de oficio, corte a medida, piezas elegantes con movimiento | **Alta** (narrativa íntima, cero llanto) |
| **06** | `06_french_bossa_chic` | French Touch & Bossa Moderna (*Jacquemus · Zara Outdoor*) | `95–116` | Reels outdoor (playa/palacio/parque), mañanas soleadas, estilo europeo | **Muy Alta** (tono cercano aspiracional) |
| **07** | `07_dtc_commercial_groove` | Nu-Disco Limpio & Funk Sofisticado (*Ruggable · Promos*) | `115–126` | **#1 PARA OFERTAS Y DESCUENTOS** (30–50% OFF, 2x1, Black Friday) | **10/10** (energía de conversión sin ser vulgar) |
| **08** | `08_december_hotel_jazz` | Hotel 5 Estrellas Jazz Lounge (*Zara Holiday*) | `85–112` | Campañas de Navidad y fin de año sofisticadas | **Alta** (promos navideñas elegantes) |

### Lista Negra Musical — Rechazo Automático (NUNCA Usar)

Descarta **de inmediato** cualquier pista (aunque sea libre de derechos) que caiga en estas categorías:
1. **Sad Piano / Piano Llorón / Melancólico de Funeral:** Hace sentir que la marca está de luto; mata el deseo de compra y vuelve soporífero cualquier video.
2. **Corporate Ukulele / Clapping / Whistling ("Happy Business 2015"):** Suena a tutorial de PowerPoint o seguro médico barato; destruye el ticket alto.
3. **Epic Movie Trailer / Cuernos Hans Zimmer / Ticking Tension:** Sobreactuado y ridículo sobre una sala de estar; genera ansiedad en vez de deseo.
4. **Ambient Sin Pulso / Música de Meditación o Sueño (`groove_score < 3.0`):** Garantiza que el usuario haga scroll antes del segundo 3.
5. **Lo-Fi Amateur Chillón o Villancicos de Supermercado:** Asociado a vlogs estudiantiles o liquidaciones de bazar.
6. **Pistas Estridentes (`brightness_hz > 2500 Hz`):** Hi-hats metálicos o sintetizadores agudos que chocan directamente con la inteligibilidad de la voz en off (rango `1.5–4 kHz`).

### Reglas Técnicas de Mezcla y Cortes al Beat (Nivel Estudio)

- **Arranca SIEMPRE en `best_start_sec`:** Jamás dejes 8 segundos de intro vacía. Entra directamente donde el *groove* ya está armado, con un `afade=t=in:d=0.45` (comercial) o `0.80` (editorial).
- **Cierre orgánico:** `afade=t=out` de `1.8s–2.4s` al final del comercial; nunca corte abrupto de música salvo remate humorístico/viral intencional.
- **Niveles exactos (LUFS / dB):**
  - **Sin voz en off:** Música integrada a `-15 a -16 LUFS` (pico máximo `-1.0 dBTP`).
  - **Con voz en off:** Voz clara al frente en `-14 a -15 LUFS` (EQ suave `highpass=f=85`, compresión limpia) y cama musical con **ducking** a `-27 a -30 LUFS` bajo la voz (`sidechaincompress` o bajada automatizada de `-12 a -15 dB`), subiendo `4–6 dB` en las pausas de respiro y en los 2 segundos finales de la oferta.
- **Presupuesto de SFX (`brand_references/sfx/*.wav`):**
  - *Offer Punch / Viral:* máximo **2–3 micro-SFX** discretos (`-18 a -22 dB`, nunca más fuertes que la música), reservados solo para un desenrollado físico o la entrada de la placa de oferta.
  - *Quiet Luxury / Storytelling:* **0 a 1 micro-SFX** (o solo textura ASMR sutil de tela). **Cero *whoosh* en cada corte.**

### Auditoría Musical en 10 Segundos Antes de Renderizar

1. **¿Tiene pulso real?** `groove_score >= 4.0` para editorial; `>= 6.0` para ofertas y VO comercial.
2. **¿Respeta el timbre cálido?** `brightness_hz` entre `950 y 2,100 Hz` (cálido/equilibrado; nunca chillón).
3. **¿Encaja con la paleta visual?** (Ej. `rh_dark_luxury` + `04_dark_luxury_minimal_pulse`, nunca `rh_dark_luxury` + bossa alegre).
4. **Prueba del silencio de 3 segundos:** Silencia mentalmente la música; si el montaje visual sigue teniendo ritmo por sí solo y al activar la música se multiplica la emoción, **la pieza está aprobada**.
