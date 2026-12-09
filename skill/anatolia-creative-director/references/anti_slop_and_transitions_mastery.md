# Manifiesto Anti-Slop y Maestría en Transiciones (Guía Ejecutiva para Agentes Opus 5.5)

> **Propósito:** Este documento existe para eliminar el "AI slop" (videos genéricos, robóticos, sin criterio editorial) y elevar cada anuncio de **Anatolia Concept** al nivel de una agencia creativa de Milán, Estocolmo o Nueva York.

---

## 1. Los 8 Pecados Capitales del "AI Slop" (PROHIBIDOS)

Si un borrador o render incurre en CUALQUIERA de estos 8 errores, **deséchalo y rehácelo antes de entregarlo**:

1. **Voz robótica TTS como audio final:** `edge-tts` sirve **únicamente** como maqueta interna para medir segundos. Para producción real exige **voz humana real** o **ElevenLabs calibrado** (revisa las voces reales del usuario en `c:\Users\alios\Downloads\ElevenLabs_*.mp3`) con respiración y pausas naturales.
2. **Clichés vacíos de IA en el copy:** Prohibido abrir con *"Transforma tu espacio"*, *"Eleva tu hogar"*, *"Descubre la elegancia"*, *"¡No te lo pierdas!"* o *"Cambia la energía de tu sala"*. Escribe verdades concretas, visuales o incómodas:
   - *Mal (slop):* "Transforma tu sala con elegancia turca."
   - *Bien (agency):* "Tu sofá costó caro. ¿Por qué tu piso sigue vacío?"
   - *Bien (agency):* "Luz blanca vs. luz cálida: la misma alfombra, dos casas distintas."
   - *Bien (agency):* "Piso frío a las 7 de la mañana vs. lana turca."
3. **El "Texto Centrado Repetido en Cada Plano":** Poner siempre el mismo subtítulo grande abajo-centro en cada clip con el mismo fade-in/fade-out hace que el video grite "plantilla automática". Alterna:
   - Planos donde **NO hay texto** (deja que el ojo disfrute la textura).
   - Etiquetas mínimas en esquina (`ESPAÑA · 200×300 CM`, `100% ALGODÓN`, `[ 02 ]`) estilo *Zara Home / cc-tapis*.
   - Una sola irrupción tipográfica grande y audaz (estilo *Jaipur SALE* o *Loewe* en esquina superior).
4. **Ritmo Plano / Metrónomo:** Ni cortes frenéticos de 1.5s todo el tiempo, ni planos dormidos de 7s todo el tiempo. Usa **ritmo acordeón** (rápido -> respira -> detalle -> impacto -> calma final).
5. **Slow-motion falso en clips de 30 fps (`setpts`):** **Jamás** bajes un clip de 30 fps a `0.85x` (se ve trabado a 10 fps). Mantén **1.00x nativo 30 fps** siempre.
6. **Clips pegados sin continuidad visual:** Nunca pegues un salón blanco luz día directo con un showroom amarillo fluorescente y luego un comedor oscuro sin **armonización de color + alternancia de escala** (`General -> Macro -> General`).
7. **Whooshes en cada corte + música de vlog triste:** Cero whooshes repetitivos. Usa música de `music_library_pro/` con `groove >= 7.0` y **J-Cuts / L-Cuts** de audio.
8. **Entregar sin ver los fotogramas reales:** Antes de elegir un clip, **SIEMPRE abre su hoja de contacto 4x4 (16 fotogramas)** con `read_file` para verificar con tus propios ojos la iluminación, nitidez, ángulo, ausencia de personas (en cuentas `NO_PEOPLE`) y que no haya cortes internos ocultos.

---

## 2. Maestría en Transiciones (Del Slop al Cine Publicitario)

Lee también `brand_references/presets/transitions_and_motion.json`.

### A. El Secreto Invisible: J-Cuts y L-Cuts (Puentes de Audio)
La diferencia #1 entre un video amateur y un comercial real de $10,000 **no es visual, es el desfase de audio de `0.35s–0.60s`**:
- **J-Cut:** El sonido del siguiente bloque (la voz diciendo *"Esta semana..."* o la entrada del bajo) arranca **`0.4s` ANTES** del corte visual. El cerebro anticipa el cambio y el corte se siente hipnótico.
- **L-Cut:** La frase anterior termina **`0.4s` DESPUÉS** de que la imagen ya pasó al plano macro de la fibra.
- **Silencio Pre-Impacto (`0.25s`):** Mutear la música exactamente 250 ms antes del golpe visual de *Antes -> Después* o antes de mostrar `50% OFF`.

### B. Cuándo Usar Cada Transición Visual
| Transición | Duración | Cuándo SÍ usarla | Cuándo NO usarla |
| :--- | :---: | :--- | :--- |
| **Corte Seco en Movimiento (`cut`)** | `0.0s` | **80% del video.** Al cambiar de Plano General -> Macro de fibra o en el golpe de la música. | Nunca entre dos planos generales casi idénticos (parece *jump-cut* accidental). |
| **Match-Cut Focal (`cut`)** | `0.0s` | Rollo lanzado -> cae en dormitorio; centro de medallón -> centro de comedor. | Si el movimiento de cámara va en direcciones opuestas. |
| **Disolvencia Fina (`dissolve`)** | `0.35–0.45s` | Solo en Quiet Luxury / cambio de capítulo / entrada a la placa final. Máximo 2 por video. | En anuncios dinámicos de ofertas o en cada corte. |
| **Dip to Black (`fadeblack`)** | `0.30s` | Separar Acto Problema -> Acto Solución (1 sola vez). | En clips rápidos. |
| **Barrido Limpio (`smoothleft`)** | `0.18s` | Comparativa rápida "Opción A / B / C". | Más lento de `0.22s` se ve viejo. |
| **Tarjeta Capítulo Mate** | `0.65s` | Estilo *Nanimarquina / cc-tapis* (`#8E0000`, `#0D613E`, `#191817`) para unir estilos distintos. | Con sombras baratas o bordes redondos. |
| **Flash Cálido de Obturador** | `0.10s` | Estilo diario fotográfico *Jacquemus / Zara Home* + `camera_shutter_soft.wav`. | Más largo de 3 frames. |

---

## 3. Flujo de Trabajo Obligatorio Para Agentes Opus 5.5 (Paso a Paso)

Cuando el usuario te pida crear un anuncio o campaña nueva para Anatolia Concept:

1. **Consulta inteligente (sin gastar contexto):**
   ```powershell
   py -3.14 "c:\Users\alios\Downloads\anatolia_video_factory\scripts\query_assets.py" videos --no-text --min-q 8 --no-people --limit 15
   py -3.14 "c:\Users\alios\Downloads\anatolia_video_factory\scripts\query_assets.py" longshots --min-dur 4.0 --no-people --limit 15
   py -3.14 "c:\Users\alios\Downloads\anatolia_video_factory\scripts\query_assets.py" music --min-groove 7.5 --limit 15
   ```
2. **Inspección visual obligatoria (16 fotogramas 4x4):** Llama `read_file` sobre las hojas `contact_sheets_16/<cuenta>/<id>.jpg` de tus 4–6 clips candidatos para elegir los **segundos exactos** de mayor estética y continuidad de luz.
3. **Inspección de referencia real:** Elige 1 Reel referente de `references/ad_blueprints_teardown.md` (y abre su hoja 4x4 en `brand_references/benchmark_sheets/`) para emular su estructura real sin copiar su producto.
4. **Diseña la historia antes de renderizar:**
   - Define **1 tensión concreta** (no cliché).
   - Define si lleva **voz en off** (ElevenLabs/humana) + **música `music_library_pro/`** con **ducking `-12 dB`** + **J-Cut**.
   - Define **cómo se ve la oferta** (1 de los 4 sistemas de alto taste: *Jaipur Clean Sale*, *Ruggable Terracotta*, *McGee Urgency*, *Zara Holiday Gold*).
5. **Renderiza a 30 fps nativos (`1.00x`) y haz QA visual obligatorio:** Extrae 4 frames del video renderizado y ábrelos con `read_file` para confirmar legibilidad, encuadre y cero personas en clips de IG/Perú antes de entregar al usuario.
