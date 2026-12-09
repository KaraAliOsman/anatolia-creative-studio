<#
.SYNOPSIS
  Descarga e instala TODOS los archivos multimedia de Anatolia Creative Studio
  (1,088 videos .mp4, 48 Reels mundiales, 179 canciones PRO .mp3, 1,088 hojas 16f, análisis y Skill v5.0)
  desde GitHub Release `v1.0-assets` con soporte de reanudación y selección por paquetes.

.EXAMPLE
  # Descargar TODO el pack completo (~7.9 GB) en .\anatolia_video_factory:
  .\download_all_assets.ps1

.EXAMPLE
  # Descargar en una carpeta específica:
  .\download_all_assets.ps1 -TargetDir "D:\AnatoliaFactory"

.EXAMPLE
  # Descargar SOLO música + 48 Reels mundiales + análisis (sin los 1,088 videos propios):
  .\download_all_assets.ps1 -OnlyCore

.EXAMPLE
  # Instalar también la Skill v5.0 globalmente en ~/.agents/skills/:
  .\download_all_assets.ps1 -InstallSkill
#>

param(
    [string]$TargetDir = "$PWD\anatolia_video_factory",
    [switch]$OnlyCore,
    [switch]$OnlyBolivia,
    [switch]$InstallSkill
)

$ErrorActionPreference = "Stop"
$Repo = "KaraAliOsman/anatolia-creative-studio"
$Tag = "v1.0-assets"
$BaseUrl = "https://github.com/$Repo/releases/download/$Tag"

$CoreBundles = @(
    "01_music_library_pro.zip",
    "02_global_benchmark_reels.zip",
    "03_analysis_and_16f_sheets.zip"
)

$BoliviaBundles = @(
    "04_raw_fb_anatoliabolivia.zip",
    "05_raw_fb_AnatoliaconceptSC.zip",
    "06_raw_fb_anatoliaconcept_lp.zip",
    "07_raw_tt_anatolia_concept_cbba.zip",
    "08_raw_tt_anatoliaconcept_s.zip",
    "09_raw_ig_anatoliaconcept_cbba.zip",
    "10_raw_ig_anatoliaconcept_lapaz.zip",
    "11_raw_ig_anatolia_santacruz.zip"
)

$ExternalBundles = @(
    "12_raw_ig_casalfombras_NO_PEOPLE.zip",
    "13_raw_ig_alfombras_turcas_NO_PEOPLE.zip",
    "14_raw_ig_mundo_de_alfombras_NO_PEOPLE.zip",
    "15_raw_tt_anatoliaconcept_peru_NO_PEOPLE.zip"
)

if ($OnlyCore) {
    $Selected = $CoreBundles
} elseif ($OnlyBolivia) {
    $Selected = $CoreBundles + $BoliviaBundles
} else {
    $Selected = $CoreBundles + $BoliviaBundles + $ExternalBundles
}

New-Item -ItemType Directory -Force -Path $TargetDir | Out-Null
$ZipCache = Join-Path $TargetDir ".downloads_tmp"
New-Item -ItemType Directory -Force -Path $ZipCache | Out-Null
$DoneMarkerDir = Join-Path $TargetDir ".installed_bundles"
New-Item -ItemType Directory -Force -Path $DoneMarkerDir | Out-Null

Write-Host "=== ANATOLIA CREATIVE STUDIO — INSTALADOR AUTOMATICO ===" -ForegroundColor Yellow
Write-Host "Destino:  $TargetDir"
Write-Host "Paquetes: $($Selected.Count) desde GitHub Release $Tag"
Write-Host ""

$i = 0
foreach ($file in $Selected) {
    $i++
    $marker = Join-Path $DoneMarkerDir "$file.done"
    if (Test-Path $marker) {
        Write-Host "[$i/$($Selected.Count)] YA INSTALADO (saltando): $file" -ForegroundColor DarkGray
        continue
    }

    $url = "$BaseUrl/$file"
    $dstZip = Join-Path $ZipCache $file
    Write-Host "[$i/$($Selected.Count)] Descargando $file ..." -ForegroundColor Cyan

    # Prefer curl.exe (built into Windows 10/11, fast + shows progress + auto-follows GitHub redirects + resume -C -)
    if (Get-Command curl.exe -ErrorAction SilentlyContinue) {
        & curl.exe -L --retry 3 --retry-delay 3 -C - --progress-bar -o $dstZip $url
        if ($LASTEXITCODE -ne 0) { throw "Error descargando $file (curl exit $LASTEXITCODE)" }
    } else {
        Invoke-WebRequest -Uri $url -OutFile $dstZip -UseBasicParsing
    }

    Write-Host "    Descomprimiendo en $TargetDir ..." -ForegroundColor Green
    # Use tar.exe (built into Windows 10/11, 10x faster than Expand-Archive on large ZIPs)
    if (Get-Command tar.exe -ErrorAction SilentlyContinue) {
        & tar.exe -xf $dstZip -C $TargetDir
        if ($LASTEXITCODE -ne 0) {
            Expand-Archive -Path $dstZip -DestinationPath $TargetDir -Force
        }
    } else {
        Expand-Archive -Path $dstZip -DestinationPath $TargetDir -Force
    }

    Remove-Item -Force $dstZip
    Set-Content -Path $marker -Value (Get-Date -Format "o")
    Write-Host "    OK: $file instalado." -ForegroundColor Green
}

Remove-Item -Recurse -Force $ZipCache -ErrorAction SilentlyContinue

if ($InstallSkill) {
    $SkillSrc = Join-Path $PSScriptRoot "skill\anatolia-creative-director"
    if (-not (Test-Path $SkillSrc)) {
        $SkillSrc = Join-Path $TargetDir "agent_skill\anatolia-creative-director"
    }
    $SkillDst = Join-Path $env:USERPROFILE ".agents\skills\anatolia-creative-director"
    if (Test-Path $SkillSrc) {
        New-Item -ItemType Directory -Force -Path (Split-Path $SkillDst) | Out-Null
        if (Test-Path $SkillDst) { Remove-Item -Recurse -Force $SkillDst }
        Copy-Item -Recurse -Force $SkillSrc $SkillDst
        Write-Host "`n[SKILL v5.0 INSTALADA] -> $SkillDst" -ForegroundColor Yellow
    }
}

Write-Host "`n=== INSTALACION COMPLETA ===" -ForegroundColor Yellow
Write-Host "Carpeta lista en: $TargetDir"
Write-Host "Prueba rapida:    py -3.14 `"$TargetDir\scripts\query_assets.py`" stats"
