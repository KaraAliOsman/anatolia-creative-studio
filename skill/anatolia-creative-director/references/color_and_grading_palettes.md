# Combinaciones de Color y Perfiles de Color Grading Ejecutables (FFmpeg)

Todos los filtros están guardados en `brand_references/presets/color_grades.json` y se aplican automáticamente con `pro_renderer.py --grade <nombre>`.

## 1. Los 6 Perfiles de Color Grading de Video

### `nordic_chiaroscuro` *(Referencia: Nordic Knots)*
- **Look:** Calidez escandinava sobria, sombras profundas con maderas cálidas y blancos crema suaves.
- **Filtro FFmpeg exacto:** `eq=contrast=1.06:brightness=-0.02:saturation=0.92:gamma=0.98,colorbalance=rs=0.03:gs=0.01:bs=-0.03:rm=0.02:bm=-0.02:rh=0.02:bh=-0.01,noise=alls=4:allf=t+u`
- **Paleta asociada:** `{"bg": "#1A1817", "surface": "#F7F7F7", "text": "#FFFFFF", "accent": "#D4AF68", "secondary": "#5B2525"}`

### `zara_golden_editorial` *(Referencia: Zara Home + McGee & Co.)*
- **Look:** Luz dorada de revista europea, negros ligeramente levantados y grano fino cinematográfico.
- **Filtro FFmpeg exacto:** `eq=contrast=1.03:brightness=0.01:saturation=0.96:gamma=1.02,colorbalance=rs=0.04:gs=0.02:bs=-0.04:rh=0.04:gh=0.02:bh=-0.03,noise=alls=5:allf=t+u`
- **Paleta asociada:** `{"bg": "#23221E", "surface": "#F8F7F3", "text": "#FFFFFF", "accent": "#C2BCAC", "secondary": "#CA462A"}`

### `ruggable_crisp_daylight` *(Referencia: Ruggable)*
- **Look:** Luz natural limpia, blancos fieles, micro-contraste nítido para máximo CTR en anuncios.
- **Filtro FFmpeg exacto:** `eq=contrast=1.08:brightness=0.02:saturation=1.06:gamma=1.01,unsharp=5:5:0.45:5:5:0.0`
- **Paleta asociada:** `{"bg": "#1A1817", "surface": "#F6F4EF", "text": "#FFFFFF", "accent": "#934B32", "secondary": "#657567"}`

### `rh_dark_luxury` *(Referencia: RH + Bang & Olufsen)*
- **Look:** Obsidiana profunda, reflejos dorados realzados, alto contraste nocturno de ticket alto.
- **Filtro FFmpeg exacto:** `eq=contrast=1.14:brightness=-0.05:saturation=0.90:gamma=0.94,colorbalance=rs=0.02:bs=-0.02:rh=0.05:gh=0.03:bh=-0.04,vignette=PI/5`
- **Paleta asociada:** `{"bg": "#121110", "surface": "#191817", "text": "#FCFAEE", "accent": "#D4AF68", "secondary": "#ACA69F"}`

### `cctapis_gallery_rich` *(Referencia: cc-tapis + Loewe)*
- **Look:** Colores de galería saturados y fieles (rojo carmesí, esmeralda, turquesa, terracota) con blancos limpios.
- **Filtro FFmpeg exacto:** `eq=contrast=1.10:brightness=0.00:saturation=1.16:gamma=0.99,unsharp=5:5:0.5:5:5:0.0`
- **Paleta asociada:** `{"bg": "#000000", "surface": "#F0F0F0", "text": "#FFFFFF", "accent": "#8E0000", "secondary": "#F2CA56"}`

### `jaipur_warm_heritage` *(Referencia: Jaipur Rugs + Beni Rugs)*
- **Look:** Calidez artesanal ámbar/terracota con riqueza en tonos rojos, índigo y lana cruda.
- **Filtro FFmpeg exacto:** `eq=contrast=1.07:brightness=-0.01:saturation=1.08:gamma=0.98,colorbalance=rs=0.05:gs=0.01:bs=-0.04:rm=0.03:bm=-0.02,vignette=PI/6`
- **Paleta asociada:** `{"bg": "#1A1412", "surface": "#F1EEE8", "text": "#FFFFFF", "accent": "#D4AF68", "secondary": "#453820"}`

## 2. Las 8 Combinaciones de Color Para Anuncios, Portadas y Gráficos

| Combo | Referencia | Fondo | Tarjeta | Texto | Acento | Cuándo usar |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Obsidiana & Oro Champán** | RH / Nordic Knots / B&O | `#141312` | `#1F1D1B` | `#FCFAEE` | `#D4AF68` | Dark Luxury, Mármol & Oro, Colección Premium |
| **Lino Crudo & Terracota** | Ruggable / McGee & Co. | `#F6F4EF` | `#EBE8DD` | `#1A1817` | `#934B32` | Anuncios de conversión, 2x1, Guías prácticas |
| **Lana Cruda & Bronce Oliva** | Beni Rugs / Nanimarquina | `#F1EEE8` | `#E7E1D5` | `#0A0A0A` | `#453820` | Artesanía, fibras naturales, corte a medida |
| **Galería Carmesí & Azafrán** | cc-tapis / Loewe | `#0C0C0C` | `#8E0000` | `#FFFFFF` | `#F2CA56` | Anti-Beige, Kazak, Persa Tabriz, Subtítulos cine |
| **Esmeralda & Marfil Festivo** | Zara Home / cc-tapis | `#0D3B2A` | `#0D613E` | `#F8F7F3` | `#EEC67F` | Campaña Navidad / Diciembre sin cliché rojo barato |
| **Piedra Cálida & Verde Salvia** | Nanimarquina / Ruggable | `#ECEAE2` | `#DCE0D8` | `#23221E` | `#657567` | Nórdico, pelo alto, dormitorios relajantes |
| **Ébano Cálido & Blanco Puro** | Jaipur Rugs SALE | `#151210` | `#261F1C` | `#FFFFFF` | `#D4AF68` | Descuentos 30–60% OFF elegantes sin badges |
| **Ocre Mediterráneo & Tiza** | Jacquemus | `#F7F4EC` | `#E9DFC8` | `#121212` | `#B86B35` | Editorial Outdoor (playa, palacio, parque) |