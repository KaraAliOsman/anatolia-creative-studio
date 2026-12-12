---
name: anatolia-creative-director
description: Dirección creativa y producción de reels/anuncios 9:16 para Anatolia Concept (alfombras turcas y persas; Cochabamba, La Paz, Santa Cruz y Concepción-Chile) con la biblioteca unificada de C:\Users\alios\Downloads\anatolia_video_factory y HyperFrames. Úsala SIEMPRE que pidan videos, campañas, reels, anuncios (Navidad, ofertas, colección), portadas, guiones o textos para Anatolia. Combina compuertas estrictas anti-repetición, QA automático, minimalismo real sin SVGs/slop, 621 dossiers con hojas de 16 fotogramas, 122 pistas curadas y 76 Reels referentes globales y turcos.
---

# Anatolia Concept — Dirección Creativa Unificada (v7.0)

Proyecto raíz: `C:\Users\alios\Downloads\anatolia_video_factory\`. Responde en español: primero la respuesta, después el detalle.

> **Fusión definitiva:** combina la disciplina anti-repetición y el motor HyperFrames de v6 (`shot_ledger.py`, `qa_video.py`, `engine/engine.py`, `reglas_del_cliente.md`, `direcciones_de_arte.md`) con la biblioteca ampliada de alto taste (**621 videos únicos con descripciones factuales + captions originales + hojas de 16 fotogramas**, **201 planos continuos `scdet`**, **122 pistas reales sin stock genérico**, **76 Reels referentes globales + 8 casas turcas top** y **minimalismo sin SVGs ni adornos AI**).
> **Este archivo se edita a mano.** Si cambias algo, sincroniza `agent_skill/anatolia-creative-director/` hacia `~/.claude/skills/`, `~/.codex/skills/` y `~/.agents/skills/`.

---

## Principios No Negociables

1. **Minimalismo editorial real (cero AI slop):**
   - **No dibujes SVGs, íconos, marcos dorados, píldoras/cajas decorativas ni tarjetas negras con brillo dorado radial.**
   - Inspírate en los **76 Reels referentes** (`brand_references/benchmark_sheets_16/`): casas turcas top (**Stepevi, Dhoku, Haremlique Istanbul, Vakko Home, Beymen, Mudo Concept, Kaşmir Home, Merinos**) y referentes mundiales (**Nordic Knots, Zara Home, Jacquemus, Loewe, cc-tapis, Jaipur Rugs**). Deja que la alfombra, la luz y una tipografía artística con aire y escala manden.
2. **Política estricta de personas y origen:**
   - **Bolivia (personas SÍ):** `fb_anatoliabolivia`, `fb_AnatoliaconceptSC`, `fb_anatoliaconcept_lp`, `tt_anatoliaconcept_s`, `tt_anatolia_concept_cbba` (+ IG Bolivia).
   - **Externas / Perú (CERO personas, CERO carteles/direcciones de Perú):** `ig_casalfombras`, `ig_alfombras_turcas`, `ig_mundo_de_alfombras`, `tt_anatoliaconcept`. Nunca uses `BLOCKED_HAS_PEOPLE`.
3. **Física real y voz real:**
   - Clips `24–30 fps` siempre a `1.00×` (cámara lenta solo en `60 fps` reales).
   - Nunca uses TTS robótico (`edge-tts`) en piezas finales; para voz en off, escribe guion natural para voz real o ElevenLabs (muestras locales en `C:\Users\alios\Downloads\ElevenLabs_*.mp3`) bajando la música `-9` a `-12 dB`.
4. **Lectura obligatoria antes de empezar:** `references/reglas_del_cliente.md` y `references/direcciones_de_arte.md` (9 direcciones, incluida `anatolia-turco-minimal`). Al escribir specs para el motor, lee `references/motor_spec.md`. El resto de `references/` es archivo de inspiración opcional.

---

## Flujo con Compuertas (Obligatorio en Cada Pieza)

### 1. Ficha del pedido (5 líneas)
Tienda(s) (`cbba`, `lp`, `sc`, `cl`) · evento y oferta **textual** del brief (nunca inventes % ni fechas) · duración (`15–30 s`, salvo que el brief pida otra cosa) · plataforma · historial reciente (`py -3.14 scripts/shot_ledger.py directions --store X`).

### 2. Tres ideas distintas -> elige una
Propón 3 conceptos en una línea cada uno que difieran en **dirección de arte Y esqueleto**. Elige el más distinto a las últimas 3 piezas de la tienda.
> **Prueba de la miniatura:** si la descripción del segundo 1 y de la mitad del video también describe una pieza anterior, descarta la idea.

### 3. Tomas frescas + Inspección Visual de 16 Fotogramas
- **Busca tomas poco usadas:** `py -3.14 scripts/shot_ledger.py pick --store X --search "..." [--no-people]`. (Para explorar descripciones completas, captions originales y planos continuos usa `py -3.14 scripts/query_assets.py describe <cuenta/id>` o `longshots`, pero **nunca** elijas siempre los mismos 10 videos top).
- **Inspección visual obligatoria:** abre la hoja 4×4 de **16 fotogramas** (`contact_sheets_16/<cuenta>/<id>.jpg`) de cada candidata para verificar luz, personas, carteles y cortes internos.
- Prefiere planos abiertos del ambiente (máximo 1–2 primeros planos de textura por pieza).

### 4. Música real y distinta en cada pieza (122 pistas cero slop)
- **Dos fuentes unificadas (ambas soportadas directo por `engine/engine.py`):**
  - `engine/music/catalog.json` (**25 pistas con beats exactos**: *Mahmut Orhan, Bonobo, Kiasmos, Tycho, Lane 8, Sade, Einaudi...*).
  - `music_library_pro/music_catalog.json` (**97 pistas curadas en 10 playlists**, cero stock YouTube/Infraction/lofi: *Islandman, Oceanvs Orientalis, Bedouin, Altın Gün, Valeron, Göksel Baktagir, Yurdal Tokcan, Anouar Brahem, Khruangbin, Hermanos Gutiérrez, Nils Frahm, Ólafur Arnalds, Hania Rani, Bill Evans, Chet Baker* + 3 playlists `ADS_SAFE_INSTRUMENTAL`).
- Nunca repitas tema de las **últimas 2 piezas** de la tienda. «Age of Emotions» solo si el brief la pide (`"music_required": true`). Avisa si el tema elegido requiere licencia para Meta Ads.

### 5. Textos nuevos, sobrios y legibles
- 2–4 mensajes concretos y visuales (cero clichés de `reglas_del_cliente.md`; el registro bloquea frases repetidas).
- Mínimos legibles en `1080×1920`: titular `>= 100 px`, frase `>= 48 px`, etiqueta `>= 28 px`, en pantalla `~1 s` por cada 3 palabras.

### 6. Dirección de arte + Cierre distinto
- Elige una de las **9 direcciones** de `references/direcciones_de_arte.md` (sin repetir las últimas 3 de la tienda).
- Alterna `endcard.style` (`classic`, `split`, `type`, `over`) respecto a la última pieza.

### 7. Construir en HyperFrames (Motor Principal)
- **Vía rápida (`engine/engine.py`):** corre desde `engine/`: `py -3.14 engine.py snap specs/<id>.json` y revisa la hoja de contacto corrigiendo cada WARNING.
- **Vía artesanal (`hyperframes` skill):** si la pieza pide composición editorial propia (ej. `anatolia-turco-minimal` tipo *Stepevi / Nordic Knots / Zara Home*), construye la escena HTML/CSS/GSAP directamente siguiendo `~/.agents/skills/hyperframes/SKILL.md` (`check --json`, `snapshot --review`, `preview --background`, `render`), dejando un spec mínimo para las compuertas 8 y 9.

### 8. Compuerta de variedad (obligatoria)
`py -3.14 scripts/shot_ledger.py check engine/specs/<id>.json --store X` debe devolver **OK** (bloquea tomas repetidas, música repetida, copy copiado, dirección y cierre repetidos). Si falla, corrige la pieza; nunca bajes los límites.

### 9. Render y Control de Calidad (obligatorio)
1. `py -3.14 engine.py render specs/<id>.json` (o `hyperframes render`).
2. `py -3.14 scripts/qa_video.py <mp4> --family <pieza> --target 15-30` (verifica duración, `-14 LUFS`, arranque sin negro y parecido con piezas previas).
3. Abre `<mp4>.qa.jpg` y revisa visualmente legibilidad, cero personas prohibidas y cero carteles de Perú.

### 10. Registrar y entregar
1. `py -3.14 scripts/shot_ledger.py register engine/specs/<id>.json --piece <pieza> --store X`
2. `py -3.14 scripts/qa_video.py <mp4> --family <pieza> --register`
3. Entrega: MP4, hoja QA, copy del post y aviso de licencia musical si aplica.

---

## Tiendas y Herramientas Rápidas
- **Cochabamba (`cbba`):** Av. América 345, entre Av. Santa Cruz y Gualberto Villarroel · `+591 714 88489` · `#5B0E1C`
- **La Paz (`lp`):** Calle 10 de Calacoto, esquina Av. Sánchez Bustamante · `+591 680 69155` · `#0B6A73`
- **Santa Cruz (`sc`):** Av. San Martín 1545, Equipetrol Norte · `+591 649 75712` · `#0E1F45`
- **Concepción (`cl`):** Av. Pedro de Valdivia 733, al lado del Sanatorio Alemán · `+56 9 3957 6102` · `#0F2433` *(sin showroom de Bolivia; decir «living»)*

| Tarea | Comando |
| :--- | :--- |
| Elegir tomas frescas / validar variedad | `py -3.14 scripts/shot_ledger.py pick / check / register / directions` |
| Dossier completo + caption de un video | `py -3.14 scripts/query_assets.py describe <cuenta/id>` |
| Buscar planos continuos / música / 76 Reels | `py -3.14 scripts/query_assets.py longshots / music / benchmarks` |
| Render HyperFrames | `py -3.14 engine/engine.py build / snap / render specs/<id>.json` |
| QA automático | `py -3.14 scripts/qa_video.py <mp4> --family <pieza> --target 15-30` |
