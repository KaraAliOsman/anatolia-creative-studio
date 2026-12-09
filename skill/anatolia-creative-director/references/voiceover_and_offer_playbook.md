# Anatolia Concept — Playbook de Locución Publicitaria, Mezcla de Audio y Ofertas de Alto Taste

> **Propósito:** Guía operativa definitiva para producir anuncios de **alta conversión con descuentos/ofertas y voz en off publicitaria ("voz de fondo tipo comercial")** sobre clips combinados de Anatolia Concept (Santa Cruz · Cochabamba · La Paz), manteniendo el estándar visual y sonoro de *Zara Home, Jaipur Rugs, Nordic Knots, RH, Ruggable, McGee & Co. y cc-tapis*.
>
> **Regla madre:** En Anatolia Concept **vendemos fuerte sin sonar baratos**. Un descuento de 30% o 50% OFF convierte más cuando suena a *venta privada de galería* que cuando grita como cuña de radio de oferta de fin de semana.

---

## 1. Reglas de Oro de Locución Publicitaria de Alto Nivel (ElevenLabs / Voz Humana)

Los datos forenses de nuestros 18 Reels benchmark (`brand_references/benchmark_audio_forensics.json`) revelan una ley inequívoca: en las marcas de diseño más rentables (*Zara Home* con 14.6% de silencio, *cc-tapis* con 13.5%, *Jaipur Rugs* con 11.2%, *Nordic Knots* con 31.9%), **el silencio respira entre frases**. Cuando la voz habla sin pausa del segundo `0.0` al `30.0`, el cerebro la percibe como spam publicitario y desliza el dedo.

### 1.1 Presupuesto Exacto de Palabras por Duración (Con Pausas de `0.4s`)

La cadencia ideal en español comercial de lujo es de **135 a 150 palabras por minuto (PPM)** reales (~2.3 palabras/segundo efectivas incluyendo respiraciones). **Jamás excedas el tope máximo** aunque el cliente pida "decir más cosas": si hay demasiada información, el excedente va en una micro-etiqueta visual, nunca acelerando la voz.

| Formato / Duración | Presupuesto Exacto | Respiro Inicial (Solo Video + Música) | Pausas Naturales Entre Frases | Cola Musical Final (Cierre / Oferta) | Cantidad Ideal de Frases | Uso Recomendado |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Spot Corto `15s`** | **32 – 38 palabras** | `0.8s – 1.2s` | 2 pausas de `0.4s` | `1.2s – 1.8s` | 3 frases cortas | Dark Luxury, Retargeting, Hook de Colección, Ticket Alto |
| **Spot Estándar `22s`** | **48 – 56 palabras** | `0.8s – 1.2s` | 3–4 pausas de `0.4s` | `1.8s – 2.4s` | 4–5 frases claras | Oferta 50% OFF, 2+ Alfombras, Antes/Después, Anti-Beige |
| **Spot Narrativo `30s`** | **68 – 76 palabras** | `1.0s – 1.5s` | 4–5 pausas de `0.4s–0.5s` | `2.0s – 2.8s` | 5–6 frases con arco | Navidad, Corte a Medida, Hogar Real con Bebé, Showroom |

#### Reglas de Respiración y Puntuación Para ElevenLabs (`Multilingual v2` / `Flash v2.5`) y Locutor Humano
1. **Regla del `0.4s`:** Entre cada idea o cambio de plano coloca una pausa real de `0.4s` (en ElevenLabs usa `<break time="0.4s" />` o un salto de línea con punto final; nunca concatenes todo en un solo párrafo).
2. **Prohibido hablar en el segundo `0.0`:** Deja siempre `0.8s` a `1.2s` de imagen limpia + entrada musical (o `0.8s` en Performance DTC) para que el ojo entienda el espacio antes de recibir información verbal.
3. **Números siempre en letras en el texto de ElevenLabs:** Escribe `"cincuenta por ciento"` en vez de `"50%"` y `"dos mil cuatrocientos bolivianos"` en vez de `"Bs. 2.400"` para evitar pronunciaciones robóticas o en inglés.
4. **Frases de máximo 14–17 palabras:** Si una frase supera 18 palabras, pártela con un punto seguido. El punto baja la entonación con elegancia; la coma constante suena ansiosa.
5. **Parámetros base sugeridos para ElevenLabs (`eleven_multilingual_v2`):**
   - `stability`: `0.55 – 0.68` (suficiente expresividad humana sin quiebres artificiales).
   - `similarity_boost`: `0.78 – 0.85`.
   - `style`: `0.15 – 0.30` (bajo; valores >0.45 exageran la voz tipo tráiler barato).
   - `speed`: `0.94 – 1.00` (nunca >1.04 en lujo).

---

### 1.2 Las 4 Personas de Voz de Anatolia Concept

Rota deliberadamente entre estas 4 direcciones vocales según la campaña (cumpliendo la **Regla Anti-Repetición** del Skill):

#### Persona 1: *Editorial Sereno* (Referencia: Zara Home · Nordic Knots · Aesop)
- **Perfil vocal:** Voz femenina o masculina de registro medio-suave, cercana al micrófono (*proximity effect*), respiración audible sutil, tono cálido de revista europea.
- **Ritmo e intención:** `130–140 PPM`. Habla como alguien que te muestra su casa en una tarde tranquila con luz natural. Cero prisa, cero tono de venta agresiva.
- **ElevenLabs cue:** `stability: 0.65`, `style: 0.15`, `speed: 0.94`.
- **Cuándo usarla:** Campaña Navidad Diciembre, Jaipur Clean Sale 50% OFF, salas luminosas, colecciones de temporada.
- **Sí / No:**
  - *Sí:* `"Diciembre tiene una luz distinta. Es el mes en que la casa vuelve a reunirse."`
  - *No:* `"¡Llegó la Navidad a Anatolia! ¡Ven y aprovecha nuestros increíbles descuentos!"`

#### Persona 2: *Experto Cercano* (Referencia: Ruggable · McGee & Co.)
- **Perfil vocal:** Voz fresca, clara y con sonrisa natural en la entonación (arquitecta/interiorista que aconseja a una amiga con criterio).
- **Ritmo e intención:** `145–155 PPM`. Ágil, concreta, entra directo al dolor real del espacio en el segundo `0.9s` y resuelve con seguridad y datos prácticos.
- **ElevenLabs cue:** `stability: 0.55`, `style: 0.28`, `speed: 1.00`.
- **Cuándo usarla:** Promo 2+ Alfombras / 15–20% OFF, Antes y Después (Performance DTC), guías de medidas, pasilleras y fácil limpieza.
- **Sí / No:**
  - *Sí:* `"Tu sala no necesita muebles nuevos. Necesita el ancla correcta bajo los pies."`
  - *No:* `"¿Cansado de tu sala aburrida? ¡Compra hoy tu alfombra con descuento!"`

#### Persona 3: *Sofisticado Nocturno* (Referencia: RH · Bang & Olufsen · Loewe)
- **Perfil vocal:** Voz grave (masculina barítono suave o femenina contralto aterciopelada), seca, precisa, con peso en las consonantes y finales de frase hacia abajo.
- **Ritmo e intención:** `125–135 PPM`. Declarativo, seguro, minimalista. Dice lo indispensable y deja que la imagen de mármol y oro haga el resto.
- **ElevenLabs cue:** `stability: 0.68`, `style: 0.12`, `speed: 0.92`.
- **Cuándo usarla:** Dark Luxury Mármol & Oro, piezas de colección Anti-Beige, ticket alto, arquitectura nocturna, artesanía y corte a medida.
- **Sí / No:**
  - *Sí:* `"Hay espacios que se decoran. Y espacios que se diseñan para permanecer."`
  - *No:* `"¡Lujo exclusivo al alcance de tus manos con precios espectaculares!"`

#### Persona 4: *Cálido Boliviano* (Showrooms Santa Cruz · Cochabamba · La Paz)
- **Perfil vocal:** Español boliviano/latinoamericano neutro y educado (sin modismos forzados ni acento artificial de doblaje neutro frío), tono humano, hospitalario y familiar.
- **Ritmo e intención:** `138–148 PPM`. Transmite confianza local real: *existimos en tu ciudad, puedes venir a tocar la textura con tu familia y te asesoramos por WhatsApp*.
- **ElevenLabs cue:** `stability: 0.58`, `style: 0.22`, `speed: 0.96`.
- **Cuándo usarla:** Hogar Real con Bebé & Fácil Limpieza (FB Bolivia), invitaciones a showroom, asesoría por foto, envíos nacionales.
- **Sí / No:**
  - *Sí:* `"Los mejores momentos de casa casi siempre pasan en el suelo. Ven a tocarlas con tu familia."`
  - *No:* `"¡Hola caseritos! ¡No dejen pasar esta súper ganga en nuestras tiendas!"`

---

### 1.3 Lista Negra de Palabras y Tics Prohibidos (Cero Radio Barata)

| Prohibido (Destruye el Lujo) | Por Qué Falla | Reemplazo Anatolia de Alta Conversión |
| :--- | :--- | :--- |
| `¡¡NO TE LO PIERDAS!!` / `¡¡CORRE YA!!` | Ansiedad de remate barato; repele ticket medio-alto | `"Por tiempo limitado."` / `"Hasta agotar curaduría."` / `"Esta semana en showroom."` |
| `¡¡SÚPER PROMO!!` / `¡¡OFERTÓN!!` / `¡¡GANGA!!` | Devalúa la percepción de origen turco/persa | `"Venta privada."` / `"Edición especial."` / `"Hasta cincuenta por ciento menos."` |
| `¡SOLO POR HOY!` (en tono gritado) | Suena falso e insistente | `"Válido hasta el domingo."` / `"Últimos días de temporada."` |
| `Calidad garantizada al mejor precio` | Cliché vacío que dice cualquier tienda genérica | `"Tejido denso de alta resistencia."` / `"Fibras hipoalergénicas de limpieza sencilla."` |
| `¡Dale clic aquí abajo!` / `¡Compra ya!` | Robótico y agresivo | `"Escríbenos la palabra SALA por WhatsApp."` / `"Envíanos una foto de tu ambiente."` |
| Signos de exclamación dobles (`¡¡ !!`) en pantalla | Ruido visual inmediato | Punto final limpio o guion medio editorial (`·`). |

---

### 1.4 Especificación Técnica de Mezcla, Loudness y Ducking (FFmpeg)

Un comercial con voz de fondo suena a agencia internacional cuando **la voz vive al frente, la música la abraza sin taparla y respira en las pausas**.

#### Objetivos de Mezcla (Master Estéreo `48 kHz / 24-bit` -> AAC `192–256 kbps`)
- **Voz en Off (`vo`):**
  - **Loudness integrado:** `-14.0 LUFS` (`±0.5 LU`), True Peak máximo `-1.0 dBTP`.
  - **Cadena tonal limpia:** Paso alto `highpass=f=80` (elimina retumbo grave), presencia sedosa `equalizer=f=3200:t=q:w=1.2:g=1.5`, control suave de sibilancias `equalizer=f=6800:t=q:w=2.0:g=-2.0`, compresión vocal `acompressor=threshold=-18dB:ratio=3:attack=8:release=120:makeup=2`.
- **Música de Fondo (`bgm`) con Ducking Real (`-12 dB`):**
  - **Sin voz (intro `0.0s–1.1s` y cierre final):** `-16 LUFS` (presencia editorial clara).
  - **Durante la voz:** bajada automática de **`-12 dB`** (queda alrededor de **`-26 LUFS`** efectivos bajo la locución).
  - **Timbre musical recomendado:** `< 1,650 Hz` (piano, cello, oud suave, deep ambient, jazz cálido) para no competir con las frecuencias de inteligibilidad de la voz (`1.8 kHz – 4.5 kHz`).
- **Curva Dinámica de 4 Momentos ("Music Lift Architecture"):**
  1. **Visual Hook Lift (`0.0s – 1.0s`):** La música arranca en su `best_start_sec` con fade-in de `0.35s` a nivel completo (`-16 LUFS`) para enganchar antes de la primera palabra.
  2. **Vocal Pocket (`1.0s – cierre`):** Entra `sidechaincompress` y baja la música suavemente `-12 dB` con `attack=35ms` y `release=420ms` (si `release` es <150ms la música "bombea" feo entre sílabas; `420ms` mantiene una alfombra sonora continua y solo sube en pausas largas >`0.7s`).
  3. **Silencio Estratégico (`0.3s` opcional antes del Antes -> Después o Reveal de Oferta):** Corta o baja la música `-18 dB` durante `0.3s` justo antes del corte de impacto + `riser_warm_swell.wav` o `sub_drop_obsidian.wav`.
  4. **Final Offer Lift & Organic Tail (`últimos 2.5s – 3.2s`):** Al terminar la última palabra, la música sube naturalmente de vuelta a `-15 LUFS` mientras aparece la oferta/cierre `ANATOLIA CONCEPT` y cierra con fade-out orgánico (`afade=t=out:d=2.2`).

#### Comando FFmpeg de Producción (Voz `-14 LUFS` + Music Ducking `-12 dB` vía `sidechaincompress` + SFX)

```powershell
# Inputs:
# 0: video_editado.mp4 (silencioso o sin audio base)
# 1: voz_off.wav (locución con pausas de 0.4s ya editadas)
# 2: musica_track.mp3 (recortada desde su best_start_sec)
# 3: brand_references/sfx/sub_drop_obsidian.wav (opcional en reveal)

ffmpeg -y `
  -i "video_editado.mp4" `
  -i "voz_off.wav" `
  -ss 23.3 -t 22.0 -i "c:\Users\alios\Downloads\anatolia_video_factory\music_library\01_quiet_luxury_piano_cello\02_iV6TNRfhpOQ_Minimal_Piano_And_Cello_Background_Music_No_Copy.mp3" `
  -i "c:\Users\alios\Downloads\anatolia_video_factory\brand_references\sfx\sub_drop_obsidian.wav" `
  -filter_complex " `
    [1:a]aformat=sample_rates=48000:channel_layouts=stereo, `
         highpass=f=80, `
         equalizer=f=3200:t=q:w=1.2:g=1.5, `
         equalizer=f=6800:t=q:w=2.0:g=-2.0, `
         acompressor=threshold=-18dB:ratio=3:attack=8:release=120:makeup=2, `
         loudnorm=I=-14:TP=-1.0:LRA=7, `
         adelay=1100|1100,asplit=2[vo_mix][vo_sc]; `
    [2:a]aformat=sample_rates=48000:channel_layouts=stereo, `
         loudnorm=I=-16:TP=-1.5:LRA=9, `
         afade=t=in:st=0:d=0.35, `
         afade=t=out:st=19.6:d=2.4[bgm_norm]; `
    [bgm_norm][vo_sc]sidechaincompress=threshold=0.025:ratio=6:attack=35:release=420:level_sc=1:makeup=1[bgm_ducked]; `
    [3:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=0.55,adelay=10200|10200[sfx_hit]; `
    [vo_mix][bgm_ducked][sfx_hit]amix=inputs=3:duration=first:dropout_transition=0:normalize=0, `
         alimiter=limit=0.95[aout] `
  " `
  -map 0:v -map "[aout]" -c:v copy -c:a aac -b:a 256k -ar 48000 "final_spot_master.mp4"
```

> **Nota técnica de calibración:** `threshold=0.025` (~`-32 dBFS`) + `ratio=6` con voz normalizada a `-14 LUFS` produce un ducking limpio de **`-11` a `-13 dB`** cada vez que entra la locución y libera suavemente en `420 ms` al cierre para el **Music Lift** final. Nunca uses `normalize=1` en `amix` porque divide el volumen por el número de pistas y destruye tu calibración a `-14 LUFS`.

---

## 2. Sistema Visual de Ofertas y Descuentos de Alto Taste (Conversión SIN Perder Lujo)

Un descuento no tiene que verse barato para detener el scroll. Lo que dispara el CTR y los mensajes por WhatsApp es **claridad instantánea en 1.2 segundos + contraste impecable + deseo aspiracional del producto intacto**.

### 2.1 Zonas Seguras Obligatorias (`1080x1920` · 9:16 Reels / TikTok / Meta Ads)
- **Margen superior seguro:** `y >= 240px` (libre de cámara, barra de estado y UI superior).
- **Margen inferior seguro:** `y <= 1520px` (libre de descripción, usuario y botón "Enviar mensaje" de Meta Ads).
- **Margen derecho seguro:** `x <= 920px` (libre de iconos de Like/Comentar/Compartir).
- **Regla del 60% de Alfombra Limpia:** Al menos el 60% del encuadre donde se aprecia el tejido, caída o sala debe permanecer **100% libre de texto**. Usa siempre degradado inferior suave (`linear-gradient(transparent -> rgba(14,13,12,0.55))` en `y=1120..1920`) en vez de bloques sólidos feos.

### 2.2 Jerarquía Exacta de los 5 Elementos de Oferta

Nunca muestres los 5 elementos a la vez en el mismo frame (satura la pantalla). Distribúyelos en el arco del anuncio:

| Elemento de Oferta | Cómo Se Escribe con Alto Taste | Prohibido (Flyer Barato) | Peso Visual y Ubicación |
| :--- | :--- | :--- | :--- |
| **1. `% OFF`** | `HASTA 50% OFF` · `20% OFF` · `SALE` (titular protagonista limpio) | `¡¡50% DE DESCUENTO!!` en estrella amarilla con sombra negra | **Nivel 1 (Héroe):** `76px–116px`, centro visual (`y=680–960`) o cierre |
| **2. `Antes / Ahora`** | `Bs. 4.800` (gris piedra `#ACA69F` con línea horizontal fina de `2px`) `→` **`Bs. 2.400`** (`#FFFFFF` o `#D4AF68`, `1.8x` más grande) | Tache gigante rojo en `X` sobre precio amarillo | **Nivel 2 (Ancla de valor):** `32px` antes / `58px` ahora, alineado en una sola línea limpia |
| **3. `2x1` / Bundle** | `2+ ALFOMBRAS  ·  20% OFF` · `2da PIEZA AL 50%` | `2X1 LOCURA TOTAL` en fuente Impact con borde blanco | **Nivel 2 (Píldora o sublínea):** `26px–32px`, tracking amplio `0.16em`, máx. 1 acento de color |
| **4. `Envío / Asesoría`** | `Envío sin costo · Asesoría por foto · Showroom` | 4 iconos verdes de check flotando por toda la pantalla | **Nivel 3 (Reductor de fricción):** `24px–28px`, `Manrope-SemiBold` o `InstrumentSans-Medium`, 1 sola línea |
| **5. `Ciudad + WhatsApp CTA`** | `Santa Cruz · Cochabamba · La Paz` + `Escribe "SALA" por WhatsApp` | Logo gigante de WhatsApp verde neón rebotando | **Nivel 3 (Cierre accionable):** Últimos `3.0s–3.5s`, centrado sobre endcard oscuro o degradado `60%` |

---

### 2.3 Los 4 Templates de Oferta de Anatolia (Fuentes `.ttf` Reales en `brand_references/fonts/`)

Todas las fuentes listadas existen instaladas en `c:\Users\alios\Downloads\anatolia_video_factory\brand_references\fonts\`.

#### Template A: **Jaipur Clean Sale** *(Descuentos fuertes 30%–50% OFF · Black Friday · Venta Privada)*
- **ADN Visual:** Editorial de lujo sin badges ni cajas. Tipografía geométrica monumental en blanco puro sobre video cálido con viñeta oscura suave (`38%` negro).
- **Paleta HEX:** Fondo/Viñeta `#0E0D0C` · Texto Principal `#FFFFFF` · Subtítulo `#F6F4EF` · Acento sutil `#D4AF68`.
- **Receta Tipográfica (`.ttf`):**
  - `eyebrow`: `Jost-Light.ttf` | `28px` | tracking `0.28em` | `UPPERCASE` | `#FFFFFF` (`y=640`)
  - `headline`: `Jost-Bold.ttf` | `116px` | tracking `0.08em` | `UPPERCASE` | `#FFFFFF` (`y=710`)
  - `subline`: `Manrope-Bold.ttf` | `30px` | tracking `0.18em` | `UPPERCASE` | `#F6F4EF` (`y=865`)
  - `cta_footer`: `CormorantGaramond-RegularItalic.ttf` | `36px` | `#D4AF68` (`y=1380`) + `Jost-Regular.ttf` `22px` ciudades (`y=1445`)
- **Estructura de ejemplo:**
  - `ANATOLIA CONCEPT`
  - **`VENTA PRIVADA`** *(o **`SALE`**)*
  - `ALFOMBRAS TURCAS  |  HASTA 50% OFF`
  - *Asesoría por WhatsApp · Santa Cruz · Cochabamba · La Paz*

#### Template B: **Ruggable Terracotta Badge** *(Bundles 2+, 2x1, Antes/Después, Performance High-CTR)*
- **ADN Visual:** Contraste perfecto entre serif cálida (deseo) y sans limpia (oferta). Usa **una sola etiqueta rectangular o pill (`#934B32` terracota o `#B30000` carmesí)** para alojar la mecánica (`2+ ALFOMBRAS · 20% OFF`).
- **Paleta HEX:** Base `#1A1817` · Marfil `#F6F4EF` · Terracota Badge `#934B32` · Carmesí Alterno `#B30000` · Salvia `#657567`.
- **Receta Tipográfica (`.ttf`):**
  - `eyebrow`: `PlayfairDisplay-RegularItalic.ttf` | `46px` | `Title Case` | `#F6F4EF` (`y=320`)
  - `headline`: `PlayfairDisplay-Bold.ttf` | `86px` | `UPPERCASE` | `#FFFFFF` (`y=385`)
  - `offer_badge`: Rectángulo limpio `padding 16px 34px`, fondo `#934B32`, texto `Manrope-ExtraBold.ttf` `28px` tracking `0.16em` `UPPERCASE` `#FFFFFF` (`y=1280`)
  - `friction_reducer`: `Manrope-SemiBold.ttf` | `26px` | `#F6F4EF` (`y=1375`)
- **Estructura de ejemplo:**
  - *Renueva más de un ambiente*
  - **`CASA EN ARMONÍA`**
  - `[ 2+ ALFOMBRAS  ·  20% OFF ]` *(badge terracota `#934B32`)*
  - `Envío sin costo · Asesoría por WhatsApp`

#### Template C: **McGee Subtle Urgency** *(Antes/Ahora, Corte a Medida, Hogar Real, Urgencia Elegante)*
- **ADN Visual:** Calidez orgánica tipo revista *Architectural Digest / McGee & Co.*. Urgencia susurrada mediante fecha o límite real en monospace fino, sin gritos visuales. Ideal para mostrar `Antes / Ahora` o beneficios incluidos.
- **Paleta HEX:** Carbón Cálido `#23221E` · Lino `#F6F4EF` · Piedra `#C2BCAC` · Bronce Oliva `#453820` · Acento Terracota Suave `#934B32`.
- **Receta Tipográfica (`.ttf`):**
  - `urgency_tag`: `SpaceMono-Regular.ttf` | `22px` | tracking `0.14em` | `UPPERCASE` | `#ECEAE2` (`y=290`, ej. `[ SOLO ESTA SEMANA ]`)
  - `headline`: `CormorantGaramond-SemiBold.ttf` | `82px` | `Title Case` | `#FFFFFF` (`y=1140`)
  - `price_before_now`: `InstrumentSans-Regular.ttf` `30px` `#C2BCAC` (tachado fino) + `InstrumentSans-Bold.ttf` `46px` `#FFFFFF` (`y=1250`)
  - `subline_benefit`: `CormorantGaramond-RegularItalic.ttf` | `36px` | `#ECEAE2` (`y=1330`)
  - `cta_line`: `InstrumentSans-SemiBold.ttf` | `24px` | tracking `0.12em` | `#F6F4EF` (`y=1420`)
- **Estructura de ejemplo:**
  - `[ SOLO ESTA SEMANA · STOCK LIMITADO ]`
  - **`Corte a Medida Incluido`**
  - `Antes Bs. 3.600`  →  **`Hoy Bs. 2.520`** *(o `Hasta 30% OFF · Envío gratis`)*
  - *Escríbenos "HOGAR" por WhatsApp · Santa Cruz · Cochabamba · La Paz*

#### Template D: **Holiday Gold Editorial** *(Navidad Diciembre · Dark Luxury Mármol & Oro · Ticket Alto)*
- **ADN Visual:** Silencio visual absoluto + serif itálica dorada (`#D4AF68` / `#EEC67F`) + corchetes editoriales estilo Zara Home. `border-radius: 0px` siempre. Cero cajas, cero rojo/verde saturado de supermercado; usa **Esmeralda Profundo `#0D3B2A`** u **Obsidiana `#121110`**.
- **Paleta HEX:** Obsidiana `#121110` · Esmeralda Navidad `#0D3B2A` · Marfil `#FCFAEE` · Oro Champán `#D4AF68` · Oro Festivo `#EEC67F`.
- **Receta Tipográfica (`.ttf`):**
  - `chapter_tag`: `SpaceMono-Regular.ttf` | `23px` | tracking `0.14em` | `#F8F7F3` (`y=295`, ej. `[ Edición Diciembre ]`)
  - `eyebrow`: `Jost-Regular.ttf` | `22px` | tracking `0.32em` | `UPPERCASE` | `#FCFAEE` (`y=660`)
  - `hero_word`: `CormorantGaramond-SemiBoldItalic.ttf` | `112px` | `Title Case` / `UPPERCASE` | `#D4AF68` (`y=715`)
  - `offer_whisper`: `Manrope-SemiBold.ttf` | `28px` | tracking `0.18em` | `UPPERCASE` | `#FCFAEE` (`y=1320`)
  - `cities`: `Jost-Light.ttf` | `23px` | tracking `0.22em` | `UPPERCASE` | `#ECEAE2` (`y=1400`)
- **Estructura de ejemplo:**
  - `[ Edición Diciembre ]`
  - **`Navidad en Casa`** *(en `#EEC67F`)*
  - `HASTA 30% OFF  ·  ENTREGA ANTES DE NOCHEBUENA`
  - `SANTA CRUZ  ·  COCHABAMBA  ·  LA PAZ`

---

### 2.4 Reglas de Subtítulos Cinéticos y Palabras Clave (Anti-Muro de Texto)

**REGLA INQUEBRANTABLE:** Jamás pegues la transcripción completa de la voz en off como un bloque de 3 o 4 líneas encima de la alfombra. El espectador ve el video en un celular de 6 pulgadas; los muros de texto tapan el tejido y parecen video genérico de CapCut.

1. **Regla de las 2 a 4 Palabras de Poder:** Muestra únicamente la **idea ancla** sincronizada al golpe de voz (2 a 4 palabras por pantalla; máximo 6 si es una frase poética corta en 1 línea).
2. **Duración mínima de lectura:** Cada bloque de texto debe vivir mínimo **`1.6s` a `2.8s`** en pantalla (nunca parpadeos palabra por palabra estilo karaoke de TikTok financiero).
3. **Ubicación fija (Anti-Salto Ocular):** Mantén los subtítulos/keywords en el mismo eje vertical durante todo el spot (`y=1300–1420`, centrado, sobre degradado suave inferior) para que el ojo no persiga texto saltando arriba y abajo.
4. **Contraste limpio:** Fuente `Manrope-SemiBold.ttf` (`36px–40px`, `#FFFFFF`) o `Inter-SemiBold.ttf` (`36px`, `#F2CA56` estilo cine documental en piezas *cc-tapis* con trazo negro fino `2px`). Prohibido usar fondos amarillos/negros cuadrados estilo "karaoke hormozi".
5. **Animación elegante:** Fade-in de `0.22s` + micro-desplazamiento ascendente de `12px` (o corte limpio en el golpe de voz). Prohibido bounce, rebote elástico o zoom agresivo.

#### Tabla de Traducción: Voz en Off → Palabra Clave en Pantalla

| Lo Que Dice la Voz en Off (Audio) | Lo Que Aparece en Pantalla (Visual) |
| :--- | :--- |
| *"Por tiempo limitado, nuestra curaduría de alfombras turcas entra en venta privada."* | **`VENTA PRIVADA`** / `Alfombras turcas` |
| *"Tejidos densos, tonos nobles y medidas reales con hasta cincuenta por ciento menos."* | **`HASTA 50% OFF`** |
| *"Esta semana, llevando dos o más alfombras, recibes veinte por ciento menos directo."* | **`2+ ALFOMBRAS · 20% OFF`** |
| *"Incluye asesoría de medidas y envío sin costo en toda Bolivia."* | `Envío sin costo · Todo Bolivia` |
| *"Escríbenos la palabra HOGAR por WhatsApp o ven a tocarlas con tu familia."* | **`WHATSAPP: "HOGAR"`** · `SC · CBBA · LP` |

---

## 3. 8 Guiones Publicitarios Completos (Listos Para Grabar y Editar)

> **Nota sobre Playlists Musicales:** Cada guion indica su carpeta recomendada en `music_library_pro/` (con su pista y `best_start_sec` exactos equivalentes ya instalados en `music_library/` para render inmediato).
> **Cumplimiento estricto de Política de Personas:** Los Guiones **1, 2, 3, 5, 6 y 7** son **100% SIN personas (`has_people: false`)**; el Guion **4** usa un hook opcional de cuenta oficial Bolivia (`people_allowed: true`, reemplazable si se busca 100% sin personas) y el Guion **8** usa exclusivamente cuentas oficiales de Bolivia con `people_allowed: true`.

---

### Guion 1: Oferta 50% OFF Elegante (Jaipur Clean Sale)

- **Duración objetivo:** `22s` | **Conteo exacto:** `54 palabras` *(presupuesto `48–56` ✓)*
- **Persona de Voz:** *Editorial Sereno* (femenina cálida, `138 PPM`)
- **Música:** `music_library_pro/01_quiet_luxury_piano_cello/` *(ref. instalada: `music_library/01_quiet_luxury_piano_cello/02_iV6TNRfhpOQ_Minimal_Piano_And_Cello_Background_Music_No_Copy.mp3`, inicio `23.3s`)*
- **Estilo Gráfico de Oferta:** **Template A — Jaipur Clean Sale** (`Jost-Light`, `Jost-Bold`, `Manrope-Bold`)
- **Color Grade:** `jaipur_warm_heritage` | **Transición:** `dissolve` (`0.75s`) | **Personas:** `has_people: false`
- **SFX clave:** `sub_drop_obsidian.wav` (`10.6s` al aparecer `50% OFF`) + `shimmer_gold_chime.wav` (`19.6s`)

| Tiempo | Plano / Clip de Anatolia | Locución Exacta (Con Pausas) | Texto en Pantalla (2–4 Palabras Clave) |
| :--- | :--- | :--- | :--- |
| `0.0s – 1.2s` | `fb_AnatoliaconceptSC/1649910816557600` (`0.5s–4.8s`, macro suavidad → sala cálida) | *(Respiro visual: solo música entrando suave a `-16 LUFS`)* | *(100% imagen limpia)* |
| `1.2s – 5.4s` | Continuación `1649910816557600` → disolvencia a `ig_casalfombras/DTLcmhojnqX` (`0.5s–3.5s`, desenrollado limpio) | *"Algunas piezas cambian una sala completa desde el primer paso."* `[0.4s]` | `ANATOLIA CONCEPT` *(eyebrow fino)* |
| `5.4s – 10.6s` | `ig_alfombras_turcas/DeaZDe9iooG` (`4.5s–7.5s`, macro relieves y flecos) → `ig_casalfombras/DSx2BOVAZso` (`8.0s–11.0s`, textura suave) | *"Por tiempo limitado, nuestra curaduría de alfombras turcas entra en venta privada."* `[0.4s]` | **`VENTA PRIVADA`** |
| `10.6s – 15.4s` | `fb_anatoliabolivia/569306829336455` (`1.0s–5.8s`, living luminoso editorial) | *"Tejidos densos, tonos nobles y medidas reales con hasta cincuenta por ciento menos."* `[0.4s]` | **`SALE`** / `HASTA 50% OFF` *(Jaipur centrado + `sub_drop`)* |
| `15.4s – 19.6s` | `fb_anatoliabolivia/815567013612406` (`3.2s–7.2s`, comedor luminoso con vista al jardín) | *"Escríbenos por WhatsApp o visítanos en Santa Cruz, Cochabamba y La Paz."* `[0.4s]` | `WhatsApp · Asesoría privada` / `SC · CBBA · LP` |
| `19.6s – 22.0s` | Disolvencia suave a cierre oscuro `#0E0D0C` + *Music Lift* y fade-out | *"Anatolia Concept. El alma de tu espacio."* | **`ANATOLIA CONCEPT`** / `HASTA 50% OFF · STOCK LIMITADO` |

---

### Guion 2: Promo 2+ Alfombras / 20% OFF (Ruggable Terracotta Badge)

- **Duración objetivo:** `22s` | **Conteo exacto:** `55 palabras` *(presupuesto `48–56` ✓)*
- **Persona de Voz:** *Experto Cercano* (`148 PPM`, ágil y claro)
- **Música:** `music_library_pro/05_architectural_deep_house_groove/` *(ref. instalada: `music_library/05_architectural_deep_house_groove/06_E6ivOrydMCw_No_Copyright__Background_music_Deep_House_Upperp.mp3`, inicio `16.0s`)*
- **Estilo Gráfico de Oferta:** **Template B — Ruggable Terracotta Badge** (`PlayfairDisplay`, `Manrope-ExtraBold`, badge `#934B32`)
- **Color Grade:** `ruggable_crisp_daylight` | **Transición:** `cut` limpio al pulso | **Personas:** `has_people: false`
- **SFX clave:** `text_pop_clean.wav` (`10.4s` al entrar badge terracota) + `whoosh_soft_luxury.wav` (`15.6s`)

| Tiempo | Plano / Clip de Anatolia | Locución Exacta (Con Pausas) | Texto en Pantalla (2–4 Palabras Clave) |
| :--- | :--- | :--- | :--- |
| `0.0s – 0.9s` | `ig_casalfombras/DSk-E7lgegZ` (`0.2s–4.8s`, dormitorio minimalista madera y crema) | *(Entrada musical limpia + luz natural)* | *(Imagen limpia)* |
| `0.9s – 5.2s` | Continuación `DSk-E7lgegZ` (dormitorio) | *"¿Por qué renovar solo la sala cuando tu casa entera pide armonía?"* `[0.4s]` | *Tu casa en armonía* |
| `5.2s – 10.4s` | `ig_mundo_de_alfombras/DAeiowySHhi` (`0.4s–3.4s`, sala contemporánea) → `fb_anatoliabolivia/976180827381393` (`8.5s–11.5s`, comedor moderno) | *"Dormitorio, living y comedor dialogan mejor cuando comparten la misma calidad textil."* `[0.4s]` | `Dormitorio · Sala · Comedor` |
| `10.4s – 15.6s` | `ig_casalfombras/DgqlsCEN9w5` (`5.0s–8.5s`, cascada de diseños turcos) → `ig_casalfombras/DTLcmhojnqX` (`12.0s–14.5s`, superposición de alfombras) | *"Esta semana, llevando dos o más alfombras, recibes veinte por ciento menos directo."* `[0.4s]` | `[ 2+ ALFOMBRAS · 20% OFF ]` *(badge `#934B32` + `text_pop`)* |
| `15.6s – 19.8s` | `ig_mundo_de_alfombras/DFTtH4ZS5m6` (`0.6s–4.0s`, cenital nórdico/botánico) | *"Incluye asesoría de medidas y envío sin costo en toda Bolivia."* `[0.4s]` | `Envío sin costo · Todo Bolivia` |
| `19.8s – 22.0s` | Cierre sobre plano amplio `fb_anatoliabolivia/1496482475608354` (`5.3s–8.0s`) + *Music Lift* | *"Envíanos una foto de tu espacio hoy."* | **`WHATSAPP: "CASA"`** / `ANATOLIA CONCEPT` |

---

### Guion 3: Campaña Navidad Diciembre (Zara Home / Holiday Gold Editorial)

- **Duración objetivo:** `30s` | **Conteo exacto:** `74 palabras` *(presupuesto `68–76` ✓)*
- **Persona de Voz:** *Editorial Sereno* (tono cálido e íntimo, `134 PPM`)
- **Música:** `music_library_pro/06_holiday_jazz_french_editorial/` *(ref. instalada: `music_library/06_holiday_jazz_french_editorial/01_TOykTA9IjrY_Christmas_Jazz_Piano_Christmas_music_No_Copyrigh.mp3`, inicio `24.5s`)*
- **Estilo Gráfico de Oferta:** **Template D — Holiday Gold Editorial** (`SpaceMono`, `CormorantGaramond-SemiBoldItalic` `#EEC67F`, `Jost-Light`)
- **Color Grade:** `zara_golden_editorial` | **Transición:** `dissolve` (`0.85s`) | **Personas:** `has_people: false`
- **SFX clave:** `camera_shutter_soft.wav` (`1.5s` al aparecer `[ Historia 01 ]`) + `shimmer_gold_chime.wav` (`27.6s`)

| Tiempo | Plano / Clip de Anatolia | Locución Exacta (Con Pausas) | Texto en Pantalla (2–4 Palabras Clave) |
| :--- | :--- | :--- | :--- |
| `0.0s – 1.5s` | `tt_anatoliaconcept/7451696004384050438` (`1.0s–6.2s`, árbol de Navidad hecho de alfombras en showroom) | *(Respiro visual navideño + piano jazz cálido)* | `[ Edición Diciembre ]` |
| `1.5s – 6.7s` | Continuación `7451696004384050438` | *"Diciembre tiene una luz distinta. Es el mes en que la casa vuelve a reunirse."* `[0.5s]` | **`Navidad en Casa`** *(serif dorada `#EEC67F`)* |
| `6.7s – 12.4s` | `ig_alfombras_turcas/DaeBzg-D5mT` (`3.2s–8.8s`, comedor festivo negro, mármol y oro) | *"Y cada cena larga, cada sobremesa y cada mañana empiezan sobre el suelo que eliges."* `[0.4s]` | `Hecho para reunirse` |
| `12.4s – 18.0s` | `tt_anatoliaconcept/7455422131111873798` (`0.2s–4.2s`, interiores rojo carmesí y esmeralda) → `tt_anatoliaconcept/7713418644394413333` (`2.5s–5.2s`, negra con paisley dorado) | *"En Anatolia Concept preparamos una edición festiva de piezas turcas en seda, lana y tonos profundos."* `[0.4s]` | `Seda · Lana · Tonos nobles` |
| `18.0s – 23.2s` | `tt_anatoliaconcept/7441635408716320055` (`0.5s–4.0s`, arte textil sobre fondo oscuro) → `ig_alfombras_turcas/DbBUzfLOuPe` (`2.5s–4.5s`, vetas doradas) | *"Hasta treinta por ciento menos y entrega inmediata antes de Nochebuena."* `[0.4s]` | **`HASTA 30% OFF`** / `Entrega antes de Nochebuena` |
| `23.2s – 27.6s` | `tt_anatoliaconcept/7451696004384050438` (`14.0s–18.0s`, sala clásica elegante en showroom) | *"Te esperamos en nuestros showrooms de Santa Cruz, Cochabamba y La Paz."* `[0.4s]` | `( Santa Cruz · Cochabamba · La Paz )` |
| `27.6s – 30.0s` | Endcard Esmeralda Profundo `#0D3B2A` + oro `#EEC67F` + *Music Lift* | *"Anatolia Concept. Navidad en casa."* | **`ANATOLIA CONCEPT`** / `Escríbenos por WhatsApp` |

---

### Guion 4: Antes y Después / Transformación de Sala (Performance DTC)

- **Duración objetivo:** `22s` | **Conteo exacto:** `54 palabras` *(presupuesto `48–56` ✓)*
- **Persona de Voz:** *Experto Cercano* (`150 PPM`, directo y magnético)
- **Música:** `music_library_pro/05_architectural_deep_house_groove/` *(ref. instalada: `music_library/05_architectural_deep_house_groove/02_7C4q3mxHg0k_Best_Luxury_Real_Estate_Music__House_Tour_aesthe.mp3`, inicio `21.1s`)*
- **Estilo Gráfico de Oferta:** **Template B — Ruggable Terracotta Badge** (`PlayfairDisplay-Bold`, `Manrope-ExtraBold`, `#934B32`)
- **Color Grade:** `ruggable_crisp_daylight` | **Transición:** `cut` seco en el reveal | **Personas:** `people_allowed: true` en clip 1 (`ig_anatolia_santacruz`, cuenta Bolivia oficial; *para versión 100% sin personas sustituir clip 1 por `ig_casalfombras/DTLcmhojnqX`*)
- **SFX clave:** `riser_warm_swell.wav` (`7.8s–9.4s`) → **silencio total `0.3s` (`9.4s–9.7s`)** → `fabric_unroll_swell.wav` + `sub_drop_obsidian.wav` (`9.7s`)

| Tiempo | Plano / Clip de Anatolia | Locución Exacta (Con Pausas) | Texto en Pantalla (2–4 Palabras Clave) |
| :--- | :--- | :--- | :--- |
| `0.0s – 0.8s` | `ig_anatolia_santacruz/DchOCM2J4vE` (`0.2s–1.8s`, habitación antes del lanzamiento de alfombra) | *(Hook visual inmediato + pulso musical)* | `ANTES` *(esquina sutil `SpaceMono`)* |
| `0.8s – 5.0s` | Continuación `DchOCM2J4vE` (`1.8s–4.5s`, movimiento lanzando la alfombra) | *"Tu sala no necesita muebles nuevos. Necesita el ancla correcta bajo los pies."* `[0.4s]` | `Un solo cambio.` |
| `5.0s – 9.4s` | `ig_alfombras_turcas/C5EGysnumjd` (`1.0s–4.2s`, transición dinámica hacia ambiente vestido) + `riser_warm_swell` | *"Mira cómo cambia la luz, la acústica y la calidez en un solo gesto."* | `Luz · Acústica · Calidez` |
| `9.4s – 9.7s` | *(Micro-pausa dramática `0.3s` de silencio musical justo antes del impacto)* | *(Silencio estratégico `0.3s`)* | *(Corte limpio)* |
| `9.7s – 15.2s` | `fb_AnatoliaconceptSC/1433568901965615` (`2.5s–6.5s`, sala real elegante instalada) → `fb_anatoliabolivia/1496482475608354` (`5.3s–8.5s`, sala moderna luminosa) | *"Nuestras alfombras turcas unen tus ambientes y resisten el ritmo real de cada día."* `[0.4s]` | **`DESPUÉS`** *(golpe `sub_drop`)* / `Alta resistencia diaria` |
| `15.2s – 19.6s` | `ig_alfombras_turcas/DeaZDe9iooG` (`4.5s–7.5s`, macro densidad de fibra) → plano general sala | *"Hoy con veinticinco por ciento menos y asesoría por foto en cinco minutos."* | `[ 25% OFF · ESTA SEMANA ]` / `Asesoría por foto en 5 min` |
| `19.6s – 22.0s` | Cierre con degradado oscuro inferior + *Music Lift* | *(Cierre musical limpio, sin voz)* | **`WHATSAPP: "SALA"`** / `ANATOLIA CONCEPT` |

---

### Guion 5: Dark Luxury Mármol & Oro (Ticket Alto)

- **Duración objetivo:** `15s` | **Conteo exacto:** `35 palabras` *(presupuesto `32–38` ✓)*
- **Persona de Voz:** *Sofisticado Nocturno* (barítono grave y pausado, `130 PPM`)
- **Música:** `music_library_pro/03_dark_luxury_cinematic_ambient/` *(ref. instalada: `music_library/03_dark_luxury_cinematic_ambient/01_k1iVL0eiodg_Copyright_Free_Ambient_Music_Minimal.mp3`, inicio `34.8s`)*
- **Estilo Gráfico de Oferta:** **Template D — Holiday Gold Editorial / Nordic Gold Whisper** (`CormorantGaramond-SemiBoldItalic` `#D4AF68`, `Jost-Regular`)
- **Color Grade:** `rh_dark_luxury` | **Transición:** `dissolve` (`0.85s`) | **Personas:** `has_people: false`
- **SFX clave:** `sub_drop_obsidian.wav` (`1.2s`) + `whoosh_soft_luxury.wav` (`5.6s`) + `shimmer_gold_chime.wav` (`13.6s`)

| Tiempo | Plano / Clip de Anatolia | Locución Exacta (Con Pausas) | Texto en Pantalla (2–4 Palabras Clave) |
| :--- | :--- | :--- | :--- |
| `0.0s – 1.2s` | `fb_AnatoliaconceptSC/1574520983582936` (`0.3s–3.8s`, macro textura petróleo y oro, *slow motion* `0.85x`) | *(Respiro oscuro + ambient grave entrando)* | *(100% imagen limpia)* |
| `1.2s – 5.6s` | Continuación `1574520983582936` → disolvencia a `ig_alfombras_turcas/DaeBzg-D5mT` (`3.2s–6.4s`, comedor negro, mármol y dorado) | *"Hay espacios que se decoran. Y espacios que se diseñan para permanecer."* `[0.4s]` | **`ESENCIA`** *(serif dorada `#D4AF68` + `sub_drop`)* |
| `5.6s – 10.6s` | `ig_casalfombras/DbBUzfLOuPe` (`2.5s–4.5s`, macro vetas doradas) → `ig_alfombras_turcas/Dej8JogisDY` (`15.0s–18.2s`, texturas mármol negro y oro) | *"Colección Mármol y Oro: relieve escultórico, brillo sutil y carácter arquitectónico."* `[0.4s]` | `COLECCIÓN MÁRMOL & ORO` |
| `10.6s – 13.8s` | `ig_casalfombras/DTlDLmGAdMj` (`8.5s–11.8s`, exhibición marmolada) | *"Piezas limitadas con asesoría privada en Santa Cruz, Cochabamba y La Paz."* | `Asesoría Privada · Showroom` |
| `13.8s – 15.0s` | Fade a obsidiana `#121110` + `shimmer_gold_chime` + *Music Lift* | *(Cierre silencioso de voz; respiración de lujo)* | **`ANATOLIA CONCEPT`** / `SC · CBBA · LP` |

---

### Guion 6: Corte Ovalado a Medida & Pasilleras (Autoridad)

- **Duración objetivo:** `30s` | **Conteo exacto:** `73 palabras` *(presupuesto `68–76` ✓)*
- **Persona de Voz:** *Sofisticado Nocturno* o *Experto Cercano* (registro seguro de taller/arquitectura, `140 PPM`)
- **Música:** `music_library_pro/02_anatolian_oud_organic_lounge/` *(ref. instalada: `music_library/02_anatolian_oud_organic_lounge/01_U6QRkhvIUpw_Arabian_Chill.mp3`, inicio `20.2s`)*
- **Estilo Gráfico de Oferta:** **Template C — McGee Subtle Urgency** (`SpaceMono-Regular`, `CormorantGaramond-SemiBold`, `InstrumentSans`)
- **Color Grade:** `nordic_chiaroscuro` | **Transición:** `dissolve` (`0.70s`) | **Personas:** `has_people: false`
- **SFX clave:** `fabric_unroll_swell.wav` (`12.2s`) + `text_pop_clean.wav` (`18.4s`) + `shimmer_gold_chime.wav` (`28.1s`)

| Tiempo | Plano / Clip de Anatolia | Locución Exacta (Con Pausas) | Texto en Pantalla (2–4 Palabras Clave) |
| :--- | :--- | :--- | :--- |
| `0.0s – 1.2s` | `tt_anatoliaconcept/7626900505473731861` (`0.5s–4.5s`, alfombra oscura con medallón botánico y flecos blancos) | *(Respiro visual + oud orgánico minimalista)* | `[ TALLER ANATOLIA ]` |
| `1.2s – 6.4s` | Continuación `7626900505473731861` → `tt_anatoliaconcept/7534483677875572024` (`2.0s–5.5s`, mandala iridiscente) | *"Una casa con personalidad rara vez encaja en medidas estándar."* `[0.4s]` | **`Hecho a Medida`** |
| `6.4s – 12.2s` | `tt_anatoliaconcept/7503672694638955831` (`0.5s–4.5s`, desenrollado cenital limpio) → `tt_anatoliaconcept/7713418644394413333` (`6.2s–9.5s`, pasillera/pieza larga) | *"Pasillos largos, comedores ovalados o rincones curvos exigen una alfombra pensada al milímetro."* `[0.4s]` | `Pasilleras · Ovaladas · Curvas` |
| `12.2s – 18.4s` | `tt_anatoliaconcept/7471333536209980677` (`4.0s–7.8s`, proceso real de corte ovalado a medida y remallado) → `tt_anatoliaconcept_s/7648369095829671189` (`5.0s–8.5s`, detalle limpio de bordes y reverso) | *"En Anatolia Concept cortamos y remallamos tu pieza a medida, respetando cada fibra y cada borde."* `[0.4s]` | `Corte y remallado artesanal` |
| `18.4s – 24.0s` | `ig_alfombras_turcas/DaN0qSgALro` (`11.8s–13.8s`, macro tejido turco) → `fb_anatoliabolivia/815567013612406` (`3.2s–7.0s`, comedor instalado) | *"Este mes, el servicio de corte a medida va incluido en compras mayores a dos metros."* `[0.4s]` | `[ SOLO ESTE MES ]` / **`Corte a Medida Incluido`** *(+ `text_pop`)* |
| `24.0s – 28.1s` | `fb_anatoliabolivia/1496482475608354` (`5.3s–9.0s`, salas modernas minimalistas) | *"Trae tus planos o medidas a nuestros showrooms en Bolivia, o cotiza por WhatsApp."* `[0.3s]` | `Envía tus medidas · WhatsApp` / `SC · CBBA · LP` |
| `28.1s – 30.0s` | Endcard carbón cálido `#23221E` + *Music Lift* y fade-out | *"Anatolia Concept. Precisión textil."* | **`ANATOLIA CONCEPT`** / `Precisión textil` |

---

### Guion 7: Anti-Beige / Piezas de Colección (cc-tapis / Arte)

- **Duración objetivo:** `22s` | **Conteo exacto:** `53 palabras` *(presupuesto `48–56` ✓)*
- **Persona de Voz:** *Sofisticado Nocturno* con filo editorial provocador (`142 PPM`)
- **Música:** `music_library_pro/02_anatolian_oud_organic_lounge/` *(ref. instalada: `music_library/02_anatolian_oud_organic_lounge/04_f5EIrZOWUq0_Oriental_Lounge.mp3`, inicio `36.5s`)*
- **Estilo Gráfico de Oferta:** **Template A — Jaipur Clean Sale** combinado con acento documental **cc-tapis** (`SpaceMono-Bold`, `Jost-SemiBold`, subtítulos clave `#F2CA56`)
- **Color Grade:** `cctapis_gallery_rich` | **Transición:** `cut` seco al beat | **Personas:** `has_people: false`
- **SFX clave:** `sub_drop_obsidian.wav` (`0.2s` en apertura carmesí) + `text_pop_clean.wav` (`15.6s`)

| Tiempo | Plano / Clip de Anatolia | Locución Exacta (Con Pausas) | Texto en Pantalla (2–4 Palabras Clave) |
| :--- | :--- | :--- | :--- |
| `0.0s – 1.0s` | `ig_mundo_de_alfombras/CwyejfUJBNB` (`16.5s–19.5s`, Kazak rojo carmesí y turquesa) | *(Golpe musical + saturación carmesí pura)* | `[ MANIFIESTO ANTI-BEIGE ]` |
| `1.0s – 5.2s` | Continuación `CwyejfUJBNB` → `ig_casalfombras/DUJAfk-Dv_6` (`0.3s–3.2s`, árbol de la vida y caucásicas vibrantes) | *"El mundo ya tiene demasiadas salas idénticas pintadas de beige."* `[0.4s]` | *"Demasiado beige."* *(amarillo galería `#F2CA56`)* |
| `5.2s – 10.4s` | `ig_mundo_de_alfombras/C2K6kGoJ5Bk` (`20.5s–24.0s`, Kilim salvia, petróleo y terracota) → `ig_mundo_de_alfombras/Cu-oKPFJLq4` (`51.0s–54.5s`, Persa Tabriz floral) | *"Un Kazak carmesí, un Kilim geométrico o un Tabriz cambian la conversación apenas entras."* `[0.4s]` | `Kazak · Kilim · Tabriz` |
| `10.4s – 15.6s` | `ig_mundo_de_alfombras/Cvx8zUUJaEo` (`32.0s–35.0s`, tribal azul marino y rojo sobre madera) → `fb_AnatoliaconceptSC/1574520983582936` (`5.0s–8.5s`, vintage petróleo/terracota) | *"No es un accesorio. Es la obra de arte que puedes pisar todos los días."* `[0.4s]` | **`ARTE EN EL SUELO`** |
| `15.6s – 19.8s` | Continuación `1574520983582936` + viñeta editorial `#0C0C0C` | *"Edición Coleccionista con veinte por ciento menos esta semana. Pide el catálogo por WhatsApp."* | **`EDICIÓN COLECCIONISTA`** / `20% OFF  |  CATÁLOGO WHATSAPP` |
| `19.8s – 22.0s` | Endcard galería negro `#0C0C0C` + *Music Lift* | *(Cierre limpio sin voz)* | **`ANATOLIA CONCEPT`** / `SC · CBBA · LP` |

---

### Guion 8: Hogar Real con Bebé & Fácil Limpieza (Emocional Bolivia FB)

- **Duración objetivo:** `30s` | **Conteo exacto:** `76 palabras` *(presupuesto `68–76` ✓)*
- **Persona de Voz:** *Cálido Boliviano* (voz femenina cercana y confiable, `144 PPM`)
- **Música:** `music_library_pro/04_warm_acoustic_home_story/` *(ref. instalada: `music_library/04_warm_acoustic_home_story/02_g722-eFclZ0_Quiet_Vlogs_Need_This_Warm__Subtle_Background_Mu.mp3`, inicio `49.2s`)*
- **Estilo Gráfico de Oferta:** **Template C — McGee Subtle Urgency** (`CormorantGaramond-SemiBold`, `InstrumentSans-Medium`, `SpaceMono`)
- **Color Grade:** `zara_golden_editorial` | **Transición:** `dissolve` (`0.75s`) | **Personas:** **`people_allowed: true`** *(100% clips verificados de cuentas oficiales Anatolia Bolivia)*
- **SFX clave:** `whoosh_soft_luxury.wav` (`12.4s`) + `text_pop_clean.wav` (`18.2s`) + `shimmer_gold_chime.wav` (`28.1s`)

| Tiempo | Plano / Clip de Anatolia | Locución Exacta (Con Pausas) | Texto en Pantalla (2–4 Palabras Clave) |
| :--- | :--- | :--- | :--- |
| `0.0s – 1.2s` | `fb_AnatoliaconceptSC/1480658350465544` (`2.0s–5.5s`, bebé gateando sobre alfombra turca) | *(Respiro emocional + guitarra acústica cálida)* | *(100% imagen limpia)* |
| `1.2s – 6.4s` | Continuación `1480658350465544` → `fb_AnatoliaconceptSC/1649910816557600` (`0.5s–4.0s`, macro suavidad → sala cálida) | *"Los mejores momentos de casa casi siempre pasan en el suelo."* `[0.4s]` | **`Hecho para vivirse`** |
| `6.4s – 12.4s` | `fb_AnatoliaconceptSC/1480658350465544` (`27.5s–31.5s`, bebé jugando feliz sobre textura suave) → `fb_anatoliaconcept_lp/1539889840409158` (`42.0s–45.5s`, pareja revisando texturas en tienda La Paz) | *"Por eso elegimos alfombras turcas hipoalergénicas, suaves al tacto y pensadas para la vida real."* `[0.4s]` | `Hipoalergénicas · Suaves` |
| `12.4s – 18.2s` | `fb_anatoliabolivia/569306829336455` (`1.0s–5.0s`, living luminoso y acogedor) → `fb_anatoliabolivia/815567013612406` (`3.2s–6.5s`, comedor luminoso con jardín) | *"Sin pelusa molesta, de limpieza sencilla y con textura mullida que abriga cada juego y cada tarde."* `[0.4s]` | `Sin pelusa · Limpieza fácil` |
| `18.2s – 23.6s` | `fb_AnatoliaconceptSC/1433568901965615` (`2.5s–6.5s`, sala real elegante instalada) | *"Aprovecha esta semana hasta treinta por ciento menos y envío gratuito en todo el país."* `[0.4s]` | `[ SOLO ESTA SEMANA ]` / **`Hasta 30% OFF`** / `Envío sin costo · Todo Bolivia` |
| `23.6s – 28.1s` | `fb_anatoliabolivia/1513225430771064` (`16.5s–20.5s`, showroom Anatolia) | *"Escríbenos la palabra HOGAR por WhatsApp o ven a tocarlas con tu familia."* `[0.3s]` | **`WHATSAPP: "HOGAR"`** / `Santa Cruz · Cochabamba · La Paz` |
| `28.1s – 30.0s` | Endcard lino oscuro `#23221E` + *Music Lift* y fade-out | *"Anatolia Concept. Hecho para vivirse."* | **`ANATOLIA CONCEPT`** |

---

## 4. Checklist Pre-Export de 60 Segundos (Antes de Subir a Meta Ads / Reels / TikTok)

Antes de aprobar cualquier anuncio con voz y oferta, verifica los 7 puntos:

1. **Conteo de palabras dentro de rango:** `15s` (32–38), `22s` (48–56) o `30s` (68–76), con respiro inicial `>= 0.8s` y pausas de `0.4s` entre ideas.
2. **Cero vocabulario de radio barata:** Ningún `"¡No te lo pierdas!"`, `"¡Corre ya!"`, `"¡Súper promo!"` ni signos de exclamación dobles.
3. **Niveles de audio verificados:** Voz a `-14 LUFS`, música ducked `-12 dB` (`~-26 LUFS`) durante la voz, *Music Lift* en intro y cierre, `alimiter=limit=0.95` en master.
4. **Cero muros de texto:** Máximo 2–4 palabras clave por pantalla, mínimo `1.6s` de permanencia, 60% del encuadre de la alfombra completamente limpio.
5. **Zonas seguras respetadas:** Todo el texto dentro de `y: 240..1520px` y `x <= 920px`, usando únicamente fuentes `.ttf` de `brand_references/fonts/`.
6. **Política de personas 100% cumplida:** Cero rostros de cuentas no-Bolivia (`ig_casalfombras`, `ig_alfombras_turcas`, `ig_mundo_de_alfombras`, `tt_anatoliaconcept`).
7. **Anti-repetición activa:** Nunca publiques dos anuncios seguidos con la misma Persona de Voz + mismo Template de Oferta + misma Playlist musical.
