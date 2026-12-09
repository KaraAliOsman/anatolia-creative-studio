# Reglas del cliente (todo lo que ya rechazó o aprobó)

Son reglas, no sugerencias: cada una viene de una pieza que el cliente devolvió.

## Material
- **Personas:** en `ig_casalfombras`, `ig_alfombras_turcas` e `ig_mundo_de_alfombras` (Lima, Perú) no puede aparecer ninguna persona, ni direcciones, logos o carteles de Perú. `tt_anatoliaconcept` también es SIN personas. Las cuentas oficiales de Bolivia sí admiten personas. Nunca uses `BLOCKED_HAS_PEOPLE`.
- `tt_anatoliaconcept` (todas sus publicaciones): SIN personas.
- `tt_anatoliaconcept/7451696004384050438` (árbol de alfombras) muestra un cartel verde de seguridad peruano entre 5,6 y 7,7 s: evita ese tramo.
- **Tomas abiertas:** el cliente quiere ver la alfombra **en el ambiente completo**. «Mucho zoom» fue una queja directa: usa como máximo 1–2 primeros planos de textura por pieza, y solo si la idea lo pide.
- **Nada de renders 3D** ni nada que parezca generado por computadora o IA.
- **Velocidad nativa:** los clips de 24–30 fps van a 1,00×. La cámara lenta solo vale en clips de 60 fps reales.
- **Variedad:** el cliente dijo «estás usando los mismos videos». Pasa `shot_ledger.py check` antes de renderizar.

## Texto y oferta
- **El gancho va en el primer segundo:** el evento o la idea está en pantalla desde el cuadro 0.
- **Descuentos:** solo los que da el brief. Por defecto, Navidad = 50% OFF y Black Friday = Hasta 60%. La campaña de diciembre 2026 es «Hasta 60% · 15 al 31 dic». **Nunca** inventes descuentos, precios, fechas, garantías, cuotas ni «últimos días».
- No escribas «Navidad» ni muestres material navideño fuera de las piezas de Navidad.
- **Portadas sin descuento.** Llevan BLACK FRIDAY o el evento, la marca, la ciudad y las fechas.
- **La tarjeta «Te esperamos en»** muestra ciudad y dirección, **sin número de teléfono**. El WhatsApp va solo en el cierre.
- En Chile se dice «living», no «sala».
- **Clichés prohibidos:** «Transforma tu espacio», «Eleva tu hogar», «Descubre la elegancia», «¡No te lo pierdas!» como gancho, «Cambia la energía». Escribe verdades concretas y visuales («Tu sofá costó caro. ¿Y el piso?»).
- **Legibilidad:** titular de 100 px o más, frase de 48 px o más y etiqueta de 28 px o más. Cada texto queda en pantalla al menos 1,2 s, más o menos 1 s por cada 3 palabras.
- **Duración:** de 15 a 30 s. Pasar de 32 s requiere que el brief lo pida.

## Diseño
- **Aprobado:** Black Friday (Clash Display + Satoshi, dorado `#E3BE76`, color de cada tienda en el cierre) y «Nueva colección» suiza (Inter Tight, minúsculas, grilla izquierda). Ver `direcciones_de_arte.md`.
- **Repetido hasta el cansancio (evítalo):** la tarjeta negra con el «60%», el texto centrado en cada plano y el mismo cierre de color en todas las piezas.
- **Rechazado:** velos circulares o degradados detrás del texto, bloques tipo sticker, paleta «viva» inventada, serif con ornamentos, marcos dorados, tulipanes decorativos, **SVGs dibujados / gráficos vectoriales "AI-made" / cajas y píldoras decorativas**, logo chico en el cierre, siete frases en 26 s y texto que se lee menos de 2,5 s.
- **Principio minimalista (referencias reales):** diseñar bien NO es meter muchos elementos ni dibujar adornos; es ser artístico con tipografía limpia, escala, espacio negativo y gestos sutiles (ej. una inclinación leve tipo *Nordic Knots*, texto blanco puro directo sobre el plano vivo tipo *Zara Home / Stepevi*, o papel marfil + tinta limpia tipo *Beymen / Dhoku*).
- **Colores de tienda:** Cochabamba borgoña `#5B0E1C`, La Paz turquesa `#0B6A73`, Santa Cruz azul noche `#0E1F45`, Concepción `#0F2433`. Son planos, sin degradado.

## Sonido
- **Música:** no hay tema por defecto. «Age of Emotions» de Mahmut Orhan fue la elegida para Black Friday, con entrada en 159,705 s, y se usa solo si el brief la pide. El cliente se quejó de «mismo audio» y de música stock genérica de YouTube (`Infraction`, `lofi`, `vlog`, `phonk`, `Pixabay`, `Mixkit`). La librería `music_library_pro/` fue purgada y renovada con **97 pistas reales de alto taste** en 10 playlists (escena moderna de Estambul/Anatolia: *Islandman, Oceanvs Orientalis, Bedouin, Altın Gün, Valeron, Satori*; atelier turco: *Göksel Baktagir, Yurdal Tokcan, Anouar Brahem*; *Khruangbin, Hermanos Gutiérrez, Nils Frahm, Ólafur Arnalds, Hania Rani, Bill Evans, Chet Baker, Kiasmos, Bonobo* + 3 playlists instrumentales `ADS_SAFE_INSTRUMENTAL`). Cada pieza lleva un tema distinto de las últimas 2 piezas de la tienda.
- Los temas de YouTube o comerciales necesitan licencia para pautarlos en Meta: avísalo.
- **Voz:** nunca uses TTS robótico. El cliente graba sus voces en ElevenLabs (modelo v4) a partir de los guiones; tú los colocas frase por frase sobre su texto y bajas la música 9 dB debajo de la voz. No generes voces con su cuenta salvo que lo pida explícitamente.

## Tiendas
| id | Ciudad | Dirección | WhatsApp |
|---|---|---|---|
| cbba | Cochabamba | Av. América 345, entre Av. Santa Cruz y Gualberto Villarroel | +591 714 88489 |
| lp | La Paz | Calle 10 de Calacoto, esquina Av. Sánchez Bustamante | +591 680 69155 |
| sc | Santa Cruz | Av. San Martín 1545, Equipetrol Norte | +591 649 75712 |
| cl | Concepción (Chile) | Av. Pedro de Valdivia 733, al lado del Sanatorio Alemán (confirmar si es 733 o 773) | +56 9 3957 6102 |
