# Biblia de Sonido, Música, Foley ASMR y Voz en Off

Ubicación del pack SFX listo para FFmpeg (royalty-free, 48kHz estéreo):
`c:\Users\alios\Downloads\anatolia_video_factory\brand_references\sfx\`

## 1. Tu Pack de 8 SFX de Estudio Listos Para Usar

| Archivo `.wav` | Uso Exacto | Volumen Mezcla |
| :--- | :--- | :---: |
| `sub_drop_obsidian.wav` | Golpe grave cinematográfico en el segundo `0.15s` al aparecer el titular (`SALE`, `ESENCIA`, `SEDA TURCA`). | `0.70–0.80` |
| `whoosh_soft_luxury.wav` | Transición sedosa en disolvencias (`dissolve`) para Zara Home, Nordic Knots y Dark Luxury. | `0.35–0.45` |
| `whoosh_fast_whip.wav` | Transición rápida para Match-Cuts, comparativas A/B/C y ritmos de 120 BPM. | `0.40–0.50` |
| `fabric_unroll_swell.wav` | Sonido orgánico de tela gruesa/lana desplegándose (potencia clips mudos de desenrollado). | `0.45–0.55` |
| `text_pop_clean.wav` | Micro-clic orgánico de madera/fieltro al aparecer una etiqueta de precio o dato técnico (`100% Algodón`). | `0.30–0.40` |
| `riser_warm_swell.wav` | Subida cálida de 1.9s justo antes del corte **Antes -> Después** (piso vacío -> sala terminada). | `0.35–0.45` |
| `shimmer_gold_chime.wav` | Brillo armónico sutil al cerrar el video con el logo `ANATOLIA CONCEPT`. | `0.45–0.55` |
| `camera_shutter_soft.wav` | Clic analógico suave para diarios visuales tipo Jacquemus / Zara Home. | `0.40–0.45` |

## 2. Dirección Musical y de Voz por Estilo

| Estilo Visual | Música (BPM y Género) | Foley / SFX | Voz en Off |
| :--- | :--- | :--- | :--- |
| **Dark Luxury (RH / Nordic Knots / B&O)** | 70–85 BPM · Cello minimalista, piano profundo, *deep ambient* | `sub_drop_obsidian` + `whoosh_soft_luxury` + `shimmer_gold_chime` | Opcional: voz grave, pausada, 3 frases máx. |
| **Sensorial ASMR (Beni / Loewe)** | Sin música o drone ambiental ultra-bajo (`-24 LUFS`) | `fabric_unroll_swell` + audio original real de roce/desenrollado | **CERO voz** (dejar respirar la textura). |
| **Anti-Beige & Artesanía (cc-tapis / Jaipur)** | 95–108 BPM · *Modern Oud / Anatolian downtempo electronic* | `sub_drop_obsidian` + cortes secos al bombo | Narración tipo documental breve con subtítulos `#F2CA56`. |
| **Conversión Performance (Ruggable)** | 112–122 BPM · *Warm indie groove / upbeat acoustic* | `riser_warm_swell` (Antes->Después) + `text_pop_clean` | Voz cercana, enérgica, hook en 1.5s, 0 rodeos. |
| **Editorial Temporada / Navidad (Zara Home)** | 80–95 BPM · Jazz acústico íntimo, cuerdas suaves, piano cálido | `camera_shutter_soft` + `whoosh_soft_luxury` | Sin voz (solo títulos `[ Historia 01 ]`) o voz susurrada. |
| **Humor & Trends Bolivia (Jacquemus / TikTok)** | Audio tendencia limpio o silencio cómico de 1.5s -> entrada de beat | `text_pop_clean` + `whoosh_fast_whip` | Audio natural real en tienda (solo cuentas Bolivia). |

## 3. Regla de Oro de Niveles de Audio
- **Voz en off:** `-14` a `-12 LUFS` (siempre protagonista y nítida).
- **Música cuando hay voz:** bajar a `-24` a `-26 LUFS` (ducking real de -12 dB).
- **Música sin voz:** `-14 LUFS` con `alimiter=limit=0.95` para que no distorsione en celulares.
- **Regla del silencio estratégico:** 0.3s de silencio total justo antes del golpe del *Después* multiplica el impacto del reveal.
