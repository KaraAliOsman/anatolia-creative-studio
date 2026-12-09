---
name: anatolia-creative-director
description: Dirección creativa y producción de reels/anuncios 9:16 para Anatolia Concept (alfombras turcas; tiendas Cochabamba, La Paz, Santa Cruz y Concepción-Chile) con la biblioteca de C:\Users\alios\Downloads\anatolia_video_factory y HyperFrames. Úsala SIEMPRE que pidan videos, campañas, reels, anuncios (Navidad, ofertas, colección), portadas, guiones o textos para Anatolia, o cuando digan que salen repetidos, genéricos o "slop". Obliga a variar tomas, música, textos, dirección de arte y cierre en cada pieza, y a pasar control de calidad antes de entregar.
---

# Anatolia: dirección creativa (v6.2)

Proyecto: `C:\Users\alios\Downloads\anatolia_video_factory\`. Responde en español: primero la respuesta, después el detalle.

> **Este archivo se edita a mano. No lo regeneres con scripts.** `build_github_portal.py` y otros 4 scripts lo sobrescribían con plantillas viejas. Si cambias algo, edita `agent_skill/anatolia-creative-director/` y copia la carpeta a `~/.claude/skills/` y a `~/.agents/skills/`.

## Principio estético (Cero Slop / Cero SVGs AI)
- **Menos es más:** estudia los **76 Reels referentes** (`brand_references/benchmark_sheets_16/`), incluyendo las **8 casas turcas top internacionales** (**Stepevi, Dhoku, Haremlique Istanbul, Vakko Home, Beymen, Mudo Concept, Kaşmir Home, Merinos**) y referentes mundiales (**Nordic Knots, Zara Home, Jacquemus, Loewe, cc-tapis, Jaipur Rugs**).
- **No dibujes adornos:** prohibido llenar la pantalla de SVGs, íconos, cajas, píldoras, marcos dorados o tarjetas negras con brillo dorado AI. Usa tipografía elegante y artística (escala, aire, asimetría o leve giro editorial) directa sobre el video real o papel/tinta limpia.
- **Música real (97 pistas curadas en `music_library_pro/`):** se eliminó todo el stock genérico de YouTube (`Infraction`, `vlog`, `lofi`, `phonk`). Usa las 10 playlists nuevas de escena moderna de Estambul/Anatolia (*Islandman, Oceanvs Orientalis, Bedouin, Altın Gün, Valeron, Satori*), atelier turco (*oud/kanun*), *Khruangbin*, piano felt europeo (*Nils Frahm, Ólafur Arnalds, Hania Rani*), jazz real en vinilo (*Bill Evans, Chet Baker*) y 3 playlists `ADS_SAFE_INSTRUMENTAL`.

## Por qué existe la v6
El cliente rechazó las piezas de diciembre 2026: «mismos videos, mismo audio, mismos textos, mismos diseños». Lo que se repetía:
- **Tomas:** siempre las mismas 10 (sala con orquídeas, comedor de mármol, puerta de madera, sala con árbol).
- **Música:** «Age of Emotions» por defecto y el jazz MoonRise repetido en las piezas de diciembre.
- **Esqueleto:** texto centrado en cada plano, la tarjeta negra del «60%» y el mismo cierre de color.
- **Letra:** serif chica que no se lee.
- **Duración:** 38–44 s.

La libertad creativa sigue, pero **dentro de estas compuertas, que no se saltan.**

Lee antes de empezar `references/reglas_del_cliente.md` y `references/direcciones_de_arte.md`. Al escribir el spec, lee `references/motor_spec.md`. El resto de `references/` es inspiración opcional.

---

## Flujo con compuertas

### 1. Ficha del pedido
Escribe en 5 líneas:
- tienda(s);
- evento y oferta **textual** del brief (o «sin oferta»);
- duración (15–30 s);
- dónde se publica;
- qué se entregó último a esa tienda (`py -3.14 scripts/shot_ledger.py directions --store X`).

### 2. Tres ideas distintas, elige una
Propón 3 conceptos de una línea cada uno: tensión concreta, dirección de arte y esqueleto. Deben diferir en dirección **y** en esqueleto. Elige el que más se aleje de las últimas 3 piezas de la tienda.

> **Prueba de la miniatura:** describe el cuadro de 1 s y el de la mitad del video. Si esa descripción también sirve para una pieza anterior, la idea está repetida.

### 3. Tomas frescas
- Busca con `py -3.14 scripts/shot_ledger.py pick --store X --search "..." [--no-people]`: ordena por las menos usadas. **No uses** `query_assets.py --sort viral` para elegir tomas.
- Mira la hoja de 16 cuadros (`contact_sheets_16/<cuenta>/<id>.jpg`) de cada candidata: personas, carteles, cortes internos, luz. El catálogo a veces marca «sin personas» un tramo que sí las tiene.
- Prefiere planos abiertos del ambiente: como máximo 1–2 primeros planos y 2 tramos por video fuente.

### 4. Música distinta en cada pieza
- **Nada de música por defecto.** Elige el tema por el concepto en `engine/music/catalog.json` o en `music_library_pro/` (playlists por estado de ánimo, con BPM y golpes medidos).
- No repitas el tema de las **últimas 2 piezas de la tienda**: el registro lo bloquea.
- «Age of Emotions» se usa solo si el brief la pide (`"music_required": true`).
- La entrada va al golpe y cae en el gancho. Si hay voz, la música baja 9 dB debajo de ella.
- Los temas de YouTube o comerciales necesitan licencia para pautar: avísalo.

### 5. Textos nuevos
- Escribe 2–4 mensajes: verdades concretas, sin clichés (lista en `reglas_del_cliente.md`).
- **No copies frases** de piezas anteriores: el registro bloquea un gancho casi igual y 2 o más líneas repetidas.
- La oferta va exactamente como en el brief.
- Tamaños mínimos: titular de 100 px, frase de 48 px y etiqueta de 28 px. Cada texto dura 1 s por cada 3 palabras.

### 6. Diseño distinto, cierre incluido
- **Dirección de arte:** una de las 8 de `direcciones_de_arte.md`, que la tienda no haya usado en sus últimas 3 piezas.
- **Cierre:** `endcard.style` puede ser `classic`, `split`, `type` u `over`, distinto del de la última pieza de la tienda.
- **La oferta** se muestra con el sistema de la dirección elegida, no siempre con la tarjeta negra del %.

### 7. Construir con HyperFrames
- **Motor por defecto:** `engine/engine.py` (spec JSON → proyecto HyperFrames → MP4). Desde `engine/` corre `py -3.14 engine.py snap specs/<id>.json` y mira la hoja de contacto. Corrige cada WARNING.
- **Si la idea necesita algo propio** (por ejemplo, el calendario de B60), escribe una composición HyperFrames a mano siguiendo la skill `hyperframes`. Aun así pasa por las compuertas 8 y 9: escribe un spec mínimo (`shots`, `music`, `texts`, `endcard`) para el registro.

### 8. Compuerta de variedad (obligatoria)
`py -3.14 scripts/shot_ledger.py check engine/specs/<id>.json --store X` tiene que dar **OK**. Bloquea:
- tomas que la tienda usó en sus últimas 6 piezas;
- más del 25 % de tomas ya usadas, o más del 40 % de videos fuente recientes;
- fuentes retiradas;
- el mismo tema musical que alguna de las últimas 2 piezas;
- un gancho casi igual a uno anterior, o 2 o más frases copiadas;
- la misma dirección que alguna de las últimas 3 piezas;
- el mismo estilo de cierre que la última pieza.

Si falla, cambia la pieza. **No bajes los límites.**

### 9. Render y control de calidad (obligatorio)
1. Corre `py -3.14 engine.py render specs/<id>.json`. El MP4 queda en `renders/pro/<tienda>/<id>.mp4`.
2. Corre `py -3.14 scripts/qa_video.py renders/pro/<tienda>/<id>.mp4 --family <pieza> --target 15-30`. Revisa:
   - duración;
   - volumen alrededor de -14 LUFS;
   - que no arranque en negro;
   - el parecido con piezas anteriores.
3. Abre `<mp4>.qa.jpg` y revisa: legibilidad, ninguna persona prohibida, ningún cartel de Perú y ningún cuadro negro vacío.

### 10. Registrar y entregar
1. `py -3.14 scripts/shot_ledger.py register engine/specs/<id>.json --piece <pieza> --store X`
2. `py -3.14 scripts/qa_video.py <mp4> --family <pieza> --register`
3. Entrega:
   - MP4, copia para celular y hoja QA;
   - descripción del post;
   - aviso de licencia musical si corresponde.

---

## Variantes por tienda
Una pieza para 4 tiendas comparte idea, dirección y música; cambian el color, la ciudad y la dirección.
Si piden «N videos distintos por tienda», cada pieza nueva pasa todas las compuertas por separado.
Concepción usa salas sin identidad de tienda, nunca el showroom de otra ciudad.

## Herramientas
| Para | Comando |
|---|---|
| Tomas, música y copy usados | `scripts/shot_ledger.py pick` / `check` / `register` / `usage` / `directions` / `retire` |
| Ficha de un video | `scripts/query_assets.py describe <cuenta/id>` |
| Música | `engine/music/catalog.json`, `music_library_pro/` (`query_assets.py music --min-groove 7`) |
| Render | `engine/engine.py` (HyperFrames) |
| Control de calidad | `scripts/qa_video.py` |

Respaldos en `agent_skill/_respaldo_v5_2026-12-09/`.
