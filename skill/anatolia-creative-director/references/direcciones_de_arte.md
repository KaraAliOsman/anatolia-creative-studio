# Direcciones de arte (obligatorio elegir una por pieza)

Cada pieza usa **una** dirección. Escríbela en el spec como `"direction": "<id>"`.
Una tienda no repite una dirección de sus **últimas 3 piezas** (`shot_ledger.py directions --store X`).
Las variantes de una misma pieza para otras tiendas sí comparten dirección.

Lo que hace que dos videos "se vean iguales" casi nunca es el color: es el **mismo esqueleto**. Por ejemplo: gancho centrado, después texto centrado abajo en cada plano, después la tarjeta de dirección, después el logo.
Cada dirección cambia ese esqueleto: dónde vive el texto, cuánto texto hay, el ritmo de corte, la transición y cómo cierra.

Medidas en un lienzo de 1080×1920. El texto vive entre y = 250 y y = 1650. Tamaños mínimos: titular 100 px, frase 48 px y etiqueta 28 px.

---

## 1. `oferta-bold`: anuncio de oferta (el aprobado en Black Friday)
- **Para:** promociones con descuento real (Black Friday, Navidad 50 %, «Hasta 60 %»).
- **Esqueleto:** gancho con la palabra del evento desde el cuadro 0, después el número grande, 3 a 5 ambientes amplios con una pastilla fija arriba, fechas o urgencia, `cta` y cierre.
- **Tipografía:** Clash Display 700, entre 180 y 240 px y centrada. Pastilla dorada en Satoshi 900. Etiquetas en Satoshi 900 con tracking de 0.3em.
- **Bloques:** `hero` (con `pill`), `big`, `badge`, `caption` (≥ 60 px), `dates`, `cta`, `endcard`.
- **Ritmo:** cortes cada 1,0–1,5 s, en el beat. 20–28 s.
- **No:** usarla para piezas sin oferta. No poner más de 4 frases.

## 2. `suizo-minimal`: 4 frases, grilla izquierda (el aprobado en «Nueva colección»)
- **Para:** marca, colección, calidad. Tono sereno.
- **Esqueleto:** 4 mensajes de 3 a 5 s, en minúsculas, con punto final y alineados a x = 80 / y = 300. Un montaje rápido de estilos en el medio, barridos del color de la tienda y el cierre.
- **Tipografía:** Inter Tight 700, 124 px, tracking -0.04em. Etiqueta de 28 px en mayúsculas, con una línea dorada de 48×3 px.
- **Bloques:** `swiss` (2 líneas como máximo, 12–13 caracteres por línea), `kinetic` (para el montaje de estilos), `trans: "wipe"`, `endcard`.
- **Ritmo:** planos largos de 2,5–4 s y un montaje rápido de 0,5 s al centro. 22–28 s.
- **No:** texto centrado, pastillas doradas ni más de 4 mensajes.

## 3. `catalogo-editorial`: como un catálogo de Zara Home o cc-tapis
- **Para:** mostrar muchos modelos, una nueva colección o un «lookbook».
- **Esqueleto:** **la mayoría de los planos sin texto.** Cada plano lleva solo una etiqueta mono chica en una esquina: `[01]  COMEDOR · 200×300`. Hay **un único** momento tipográfico grande, al 60 % de la pieza. El cierre es sobrio.
- **Tipografía:** Space Mono Bold de 30–34 px en mayúsculas para las etiquetas, e Instrument Sans para la subetiqueta. El titular único va en Clash 700.
- **Bloques:** `label` (con `index`, alternando `pos` entre bl, br y tr), un `hero` sin pastilla, `endcard`.
- **Ritmo:** corte seco en cada beat (0,5–1 s) en la parte rápida y planos de 2 s en la parte lenta. 15–22 s.
- **No:** captions centradas ni oscurecer todo el video (`base_dim` de 0.08).

## 4. `capitulos-de-color`: tarjetas del color de la tienda (como Nanimarquina)
- **Para:** organizar por ambiente (sala, comedor, dormitorio), estilos o pasos.
- **Esqueleto:** una tarjeta de color de pantalla completa (0,6–1,0 s) con una palabra enorme, seguida de 2–3 planos **sin texto** de ese ambiente. Se repite 3 veces y termina en el cierre.
- **Tipografía:** Clash 700, entre 220 y 260 px, sobre el color plano de la tienda. Kicker dorado de 32 px.
- **Bloques:** `chapter` (3 como máximo), planos limpios, `cta`, `endcard`.
- **Ritmo:** tarjeta corta, planos de 1,5–2 s. 16–24 s.
- **No:** texto sobre el video entre capítulos.

## 5. `ritmo-tipografico`: una palabra por golpe
- **Para:** ganchos virales y anuncios cortos de 10–15 s.
- **Esqueleto:** las palabras ocupan todo el ancho, una por beat, sobre cortes igual de rápidos (0,4–0,5 s). Después hay una pausa con un plano lento sin texto y al final el cierre.
- **Tipografía:** Clash 700 en mayúsculas, ajustada al ancho (hasta 300 px). La última palabra va en dorado.
- **Bloques:** `kinetic` (`every` igual al período del beat), planos cortos, `endcard` de 3 s.
- **Ritmo:** de 12 a 15 s en total. La música tiene que tener golpe (120–128 BPM).
- **No:** más de 8 palabras ni frases completas.

## 6. `revelacion`: del rollo al ambiente (satisfactorio, de sonido)
- **Para:** variedad y calidad, sin oferta.
- **Esqueleto:** un rollo o un volteo en cenital, montado en el beat, que termina en la alfombra instalada en un ambiente amplio. **Solo dos textos:** el gancho y la última línea. Aprovecha el sonido real del desenrollado si está limpio.
- **Tipografía:** el gancho en `swiss` o en `hero` sin pastilla y la última línea en `caption` de 56 px.
- **Bloques:** 6–10 planos, `trans: "cut"` y una sola `fade` antes del cierre.
- **Ritmo:** se acelera hacia la revelación. 14–18 s.

## 7. `documental-tienda`: personas reales de Bolivia
- **Para:** confianza («te asesoramos»), equipo, tienda. **Solo con cuentas de Bolivia con personas permitidas.**
- **Esqueleto:** las manos del equipo mostrando, la tienda y la voz real del presentador si existe. Rótulo inferior con el nombre del ambiente o del modelo. Nada de hype.
- **Tipografía:** Instrument Sans 600, 40 px, en rótulo inferior con una línea dorada. Una sola frase grande al final.
- **Bloques:** `label` (`pos` en bl), `caption`, `cta`, `endcard`.
- **Ritmo:** planos de 2–3 s. 18–28 s.

## 8. `guia-util`: contenido que se guarda (educativo)
- **Para:** medidas, cuidado, cómo elegir.
- **Esqueleto:** el gancho en forma de pregunta concreta y 3 pasos numerados, cada uno sobre su ambiente, con un plano limpio entre pasos. Cierra con «te asesoramos».
- **Tipografía:** `step` (número dorado de 150 px y título de 84 px alineados a la izquierda) y cuerpo de 44 px.
- **Bloques:** `hero` (pregunta), `step` ×3, `cta`, `endcard`.
- **Ritmo:** 2,5–3,5 s por paso. 22–28 s.

## 9. `anatolia-turco-minimal`: alta casa turca internacional (Stepevi / Dhoku / Haremlique Istanbul / Nordic Knots)
- **Para:** campañas de lujo, descuentos fuertes sin parecer liquidación (`50%` / `60%`), lanzamientos editoriales y piezas de alto impacto estético.
- **Esqueleto:** planos limpios que respiran sin SVGs, sin cajas, sin píldoras y sin tarjetas negras con brillo dorado. Tipografía artística directa sobre el plano vivo (una cifra o titular condensado con leve inclinación `-4°` a `-6°`, o lockup tipo *Stepevi* con wordmark fino arriba + porcentaje limpio sin caja + corte a banda de textura real o plano final vivo con texto blanco puro).
- **Tipografía:** `CormorantGaramond` / `Oswald` / `Jost Light` / `Clash Display` — máximo 2 fuentes por pieza, **cero elementos dibujados o SVGs**.
- **Música:** `01_istanbul_anatolian_modern` (*Islandman, Oceanvs Orientalis, Valeron*), `02_turkish_atelier_oud_kanun`, `04_european_felt_piano_strings` o `05_real_vinyl_jazz_trio`.
- **Ritmo:** cortes limpios al pulso con aire visual (18–28 s). **No:** cajas opacas, degradados radiales, bordes ni íconos vectoriales.

---

## Cierre y música por dirección (puntos de partida, no fijos)
| Dirección | Cierre sugerido | Música (estado de ánimo) |
|---|---|---|
| oferta-bold | classic | house con golpe a 120–128 BPM |
| suizo-minimal | split | deep house elegante e instrumental |
| catalogo-editorial | type | minimal, piano o electrónica suave |
| capitulos-de-color | classic con otro título, o type | house luminoso |
| ritmo-tipografico | over | algo con golpe marcado |
| revelacion | over | sonido real más una pista suave |
| documental-tienda | split | acústico o jazz suave, con voz |
| guia-util | type | instrumental tranquilo |

## Cómo se combinan dentro de una campaña
- En una campaña de 4 piezas, usa **4 direcciones distintas**.
- Las piezas de oferta pueden usar `oferta-bold`, `ritmo-tipografico` o `capitulos-de-color`. Solo las de oferta llevan el número.
- Si dudas entre dos, elige la que **no** use texto centrado sobre el video. Es el patrón que más se repitió.
