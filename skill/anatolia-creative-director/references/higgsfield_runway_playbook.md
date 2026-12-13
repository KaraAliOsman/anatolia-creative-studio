# Higgsfield & Runway — Guía de Complemento Cinematográfico (Cero Slop)

Para **cualquier agente IA multimodal** trabajando en Anatolia Concept con plugins de **Higgsfield** y **Runway** conectados.

> **Principio rector:** El producto real (la alfombra turca o persa filmada en tienda o sala real) es sagrado. Higgsfield y Runway existen para **elevar el lenguaje cinematográfico alrededor del metraje real**, nunca para inventar alfombras falsas ni personas falsas.

---

## Cuándo SÍ sumar Higgsfield o Runway (alto impacto, cero aspecto IA)

1. **Extensión de plano limpio (`Extend` / `Image-to-Video` desde último o primer fotograma real):**
   - Cuando un plano real de una alfombra es hermoso pero dura solo `1.5–2.2 s` y la música pide `4 s` de respiración.
   - Usa el primer o último fotograma limpio de nuestro archivo (`raw/`) como frame ancla y genera un movimiento de cámara sutil (`slow dolly push-in`, `gentle lateral slide`, `architectural tilt`).
2. **Movimientos de cámara imposibles de grabar a mano (`Higgsfield Camera Control`):**
   - Desde una foto o fotograma nítido de una sala con alfombra real: `crane down`, `orbit 15°`, `handheld subtle drift` o `macro pull-back reveal` que arranque en el tejido y revele la sala completa.
3. **Puentes atmosféricos y transiciones de luz (`3–4 s` máx. en toda la pieza):**
   - Un barrido de luz solar tibia cruzando madera y travertino, cortinas de lino moviéndose con viento suave, o humo/polvo de luz cálida en hora dorada para abrir o conectar dos clips reales de distintas cuentas (`cross-video remix`) con paletas distintas.
4. **Limpieza y pulido (`Runway Inpainting / Erase`):**
   - Borrar una etiqueta blanca de precio, un cable en el piso, un zapato en el borde del encuadre o un cartel irrelevante que arruinaría un plano buenísimo.
5. **Reiluminación / consistencia de color:**
   - Unificar la luz fría de un clip de tienda con la luz cálida de una sala cuando mezclas clips de distintas sucursales.

---

## Cuándo NO usar generación IA (evita el aspecto artificial)

- **Nunca alteres el patrón, relieve o color real de la alfombra** al punto de que el cliente venga a tienda buscando un diseño que no existe.
- **Nunca generes personas/vendedores falsos** con aspecto plástico o "stock IA". Si necesitas rostro o manos reales, usa metraje real de las cuentas oficiales de Bolivia (`PEOPLE_OK`).
- **Nunca reemplaces toda la pieza con renders 3D/CGI vacíos**: los mejores spots de *Stepevi*, *Dhoku*, *Nordic Knots* y *Zara Home* combinan textura táctil real con ritmo y tipografía editorial sobria.
- **Evita cámara hiper-acelerada, morphs surrealistas o "efectos mágicos"** (alfombras voladoras, partículas doradas, destellos AI). Eso destruye la percepción de lujo arquitectónico.

---

## Flujo recomendado para cualquier agente IA multimodal

1. **Mira primero el metraje real** (`raw/` + campo `ai_enhance_idea` en `analysis/video_descriptions_master.json`, donde cada video ya indica si conviene extenderlo, estabilizarlo o dejarlo tal cual).
2. **Ancla el 75–90% de la pieza en video real** (mezclando planos limpios de distintas cuentas según política de personas).
3. **Aplica Higgsfield o Runway con precisión quirúrgica** solo donde eleve la calidad: un plano de apertura arquitectónico que enganche en el segundo `0`, una extensión suave en cámara lenta real, o la limpieza de un objeto distractor.
4. **Ensambla y renderiza en HyperFrames** con tipografía editorial minimalista y una de las 122 pistas reales curadas.
