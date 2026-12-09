#!/usr/bin/env bash
set -euo pipefail

# Descarga e instala TODOS los archivos multimedia de Anatolia Creative Studio (~7.9 GB)
# desde GitHub Release v1.0-assets (1,088 videos .mp4, 48 Reels mundiales, 179 MP3 PRO, hojas 16f y análisis).
# Uso:
#   ./download_all_assets.sh                      # Descarga todo en ./anatolia_video_factory
#   ./download_all_assets.sh /ruta/destino        # Carpeta personalizada
#   ./download_all_assets.sh ./factory --core     # Solo música + 48 Reels + análisis

TARGET_DIR="${1:-$PWD/anatolia_video_factory}"
MODE="${2:-all}"
BASE_URL="https://github.com/KaraAliOsman/anatolia-creative-studio/releases/download/v1.0-assets"

CORE=(
  "01_music_library_pro.zip"
  "02_global_benchmark_reels.zip"
  "03_analysis_and_16f_sheets.zip"
)
ALL_VIDEOS=(
  "04_raw_fb_anatoliabolivia.zip"
  "05_raw_fb_AnatoliaconceptSC.zip"
  "06_raw_fb_anatoliaconcept_lp.zip"
  "07_raw_tt_anatolia_concept_cbba.zip"
  "08_raw_tt_anatoliaconcept_s.zip"
  "09_raw_ig_anatoliaconcept_cbba.zip"
  "10_raw_ig_anatoliaconcept_lapaz.zip"
  "11_raw_ig_anatolia_santacruz.zip"
  "12_raw_ig_casalfombras_NO_PEOPLE.zip"
  "13_raw_ig_alfombras_turcas_NO_PEOPLE.zip"
  "14_raw_ig_mundo_de_alfombras_NO_PEOPLE.zip"
  "15_raw_tt_anatoliaconcept_peru_NO_PEOPLE.zip"
)

if [[ "$MODE" == "--core" ]]; then
  BUNDLES=("${CORE[@]}")
else
  BUNDLES=("${CORE[@]}" "${ALL_VIDEOS[@]}")
fi

mkdir -p "$TARGET_DIR/.downloads_tmp" "$TARGET_DIR/.installed_bundles"
echo "=== ANATOLIA CREATIVE STUDIO — DESCARGA AUTOMÁTICA (${#BUNDLES[@]} paquetes) ==="
echo "Destino: $TARGET_DIR"

i=0
for f in "${BUNDLES[@]}"; do
  i=$((i + 1))
  marker="$TARGET_DIR/.installed_bundles/$f.done"
  if [[ -f "$marker" ]]; then
    echo "[$i/${#BUNDLES[@]}] YA INSTALADO: $f"
    continue
  fi
  echo "[$i/${#BUNDLES[@]}] Descargando $f..."
  curl -fL --retry 3 --retry-delay 3 -C - --progress-bar -o "$TARGET_DIR/.downloads_tmp/$f" "$BASE_URL/$f"
  echo "    Descomprimiendo..."
  unzip -oq "$TARGET_DIR/.downloads_tmp/$f" -d "$TARGET_DIR"
  rm -f "$TARGET_DIR/.downloads_tmp/$f"
  date -u +"%Y-%m-%dT%H:%M:%SZ" > "$marker"
done

rmdir "$TARGET_DIR/.downloads_tmp" 2>/dev/null || true
echo "=== LISTO: Todo instalado en $TARGET_DIR ==="
