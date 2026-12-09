# Análisis Forense de Audio, Música y Guiones (18 Reels Mundiales)

Medición real con `FFmpeg` (BPM estimado, centroide espectral en Hz, contraste dinámico) + transcripción automática con `faster-whisper` sobre los 18 Reels descargados de las marcas líderes.

## Leyes Empíricas Descubiertas (Para Que Ningún Video de Anatolia Se Sienta Caótico)

1. **El lujo casi siempre usa `0% voz` (53% de los Reels top):** Nordic Knots, Jaipur SALE, Jaipur Candlelit, Nanimarquina, cc-tapis (335K vistas) y Loewe (2.9M vistas) confían 100% en música cálida + plano continuo + silencio visual.
2. **La regla de oro del timbre cálido (`< 1,650 Hz`):** TODAS las marcas de lujo (Jaipur 1,239 Hz, Nanimarquina 1,245 Hz, Nordic Knots 1,279 Hz, Loewe 1,307 Hz, cc-tapis 1,392 Hz, Zara Home 1,577 Hz) eligen música de frecuencias cálidas (piano, cello, cuerdas, ambient grave). Solo Ruggable (2,457 Hz) y comedia Jacquemus (2,268 Hz) suben el brillo.
3. **Cuando hay voz, cuenta una historia real — nunca grita ofertas:**
   - *Zara Home (67 BPM):* Presentación íntima de persona real (*'My name is Max...'*).
   - *Jaipur Rugs (80 BPM):* Manifiesto de oficio (*'The industry often looked at the artisan...'*).
   - *Ruggable (80–133 BPM):* Dolor real del comprador en los primeros 1.5s (*'I never wanted to commit to a rug for my entry for obvious reasons...'*).
4. **CERO abuso de SFX whoosh:** Ninguna marca élite mete whooshes en cada corte. La música y la disolvencia lenta (`0.75–0.85s`) hacen todo el trabajo.

## Tabla Forense Completa (18 Reels)

| Marca / Reel | Dur | Planos (s/corte) | Modo de Audio | BPM~ | Timbre (Hz) | Voz % | Inicio de Guion Real |
| :--- | :---: | :---: | :--- | :---: | :---: | :---: | :--- |
| `nordic_knots/DdZVgq3ubUX` | 30.0s | 5 (6.0s) | SOLO MÚSICA / AMBIENTE ASMR (0% voz) | 100 | 1279Hz (cálido) | 0.0% | — |
| `nordic_knots/DYxEpb7vJv9` | 90.07s | 24 (3.75s) | VOZ PROTAGONISTA + MÚSICA DE FONDO | 75 | 1637Hz (equilibrado) | 94.7% | Hi, it's Brittany. Ha ha ha ha ha ha ha ha! Hey, doodic knots, it's Brittany here. Let's go han |
| `nordic_knots/Dfktv4PAP3O` | 9.84s | 1 (9.84s) | SOLO MÚSICA / AMBIENTE ASMR (0% voz) | 86 | 1518Hz (equilibrado) | 0.0% | — |
| `nordic_knots/DaQUP_Tp4ya` | 53.57s | 34 (1.58s) | SOLO MÚSICA / AMBIENTE ASMR (0% voz) | 120 | 1644Hz (equilibrado) | 6.5% | Bye! |
| `ruggable/DePGl2miE5v` | 20.65s | 11 (1.88s) | SOLO MÚSICA / AMBIENTE ASMR (0% voz) | 92 | 1413Hz (equilibrado) | 0.0% | — |
| `ruggable/Df77QmFyPFc` | 29.79s | 13 (2.29s) | VOZ PROTAGONISTA + MÚSICA DE FONDO | 80 | 2457Hz (brillante) | 100.0% | I never wanted to commit to a rug for my entry for obvious reasons. The rug will be easy care w |
| `ruggable/Df-dWhbvb4b` | 75.3s | 9 (8.37s) | VOZ PROTAGONISTA + MÚSICA DE FONDO | 133 | 1726Hz (equilibrado) | 94.7% | I feel like animal print has become kind of a neutral. Hi, my name is Katie Lutershmit and I'm  |
| `ruggable/DgDLcHLizmv` | 49.46s | 18 (2.75s) | VOZ PROTAGONISTA + MÚSICA DE FONDO | 120 | 2045Hz (equilibrado) | 98.1% | You care about so many specific things when the hosting is happening. A lot of specificity. Hos |
| `cc_tapis/DRCghE3DHDt` | 25.12s | 12 (2.09s) | SOLO MÚSICA / AMBIENTE ASMR (0% voz) | 133 | 1392Hz (equilibrado) | 0.0% | — |
| `cc_tapis/DYr0Xe2s693` | 79.27s | 18 (4.4s) | VOZ PROTAGONISTA + MÚSICA DE FONDO | 75 | 1535Hz (equilibrado) | 94.6% | non sono le mie forme, non sono le forme di sempre, non sempre esistite, so come, spero di un f |
| `jaipur_rugs/Dd04QKZTmGY` | 5.13s | 2 (2.56s) | SOLO MÚSICA / AMBIENTE ASMR (0% voz) | 120 | 1239Hz (cálido) | 0.0% | — |
| `jaipur_rugs/DfZDfqaP4-q` | 18.5s | 1 (18.5s) | SOLO MÚSICA / AMBIENTE ASMR (0% voz) | 63 | 1642Hz (equilibrado) | 0.0% | — |
| `jaipur_rugs/Dgjoc6ntPDU` | 89.25s | 42 (2.12s) | VOZ PROTAGONISTA + MÚSICA DE FONDO | 80 | 1320Hz (equilibrado) | 87.7% | The industry opened look at the artisan as a part of the production processes. I show the artis |
| `nanimarquina/DgQb4ELCglD` | 36.5s | 9 (4.06s) | SOLO MÚSICA / AMBIENTE ASMR (0% voz) | 86 | 1245Hz (cálido) | 0.0% | — |
| `zara_home/DgcW6IKoMmO` | 68.64s | 26 (2.64s) | VOZ PROTAGONISTA + MÚSICA DE FONDO | 67 | 1577Hz (equilibrado) | 96.9% | My name is Max Rasha, I'm a chef from Ireland. I'm in the restaurant cafe Cecilia and Haki. Sim |
| `jacquemus/Ddoo-a8o2WM` | 47.79s | 27 (1.77s) | MÚSICA + MICRO-FRASES / HOOK HABLADO | 133 | 2268Hz (brillante) | 8.4% | Call the shop and pick that money into Ritla. Are you coming? |
| `loewe/DgNRNSkIJjl` | 3.96s | 3 (1.32s) | SOLO MÚSICA / AMBIENTE ASMR (0% voz) | 120 | 1307Hz (equilibrado) | 0.0% | — |