# Instalace prostředí studia Učebna č.12 (spouštět v PowerShellu ve složce repozitáře)
#   powershell -ExecutionPolicy Bypass -File setup.ps1
Write-Host "== Python 3.12 (stabilní kvůli knihovnám pro GPU) =="
py -3.12 --version 2>$null
if ($LASTEXITCODE -ne 0) { py install 3.12 }
py -3.12 --version
if ($LASTEXITCODE -ne 0) { Write-Host "Python 3.12 se nepodařilo nainstalovat – spusť 'py install 3.12' ručně a setup zopakuj."; exit 1 }
if (-not (Test-Path .venv\Scripts\python.exe)) { py -3.12 -m venv .venv }
$ErrorActionPreference = "Stop"
.\.venv\Scripts\python -m pip install --upgrade pip
.\.venv\Scripts\python -m pip install -r requirements.txt
Write-Host "== Chromium pro render grafiky =="
.\.venv\Scripts\python -m playwright install chromium
Write-Host "== Složky na disku H: =="
foreach ($d in "H:\Ucebna\Vstup","H:\Ucebna\Projekty","H:\Ucebna\Assets\sfx","H:\Ucebna\Assets\music","H:\Ucebna\Assets\meme","H:\Ucebna\Assets\logo") {
  if (-not (Test-Path $d)) { New-Item -ItemType Directory -Path $d | Out-Null }
}
Write-Host "== Test GPU přepisu =="
.\.venv\Scripts\python -c "from ucebna.prepis import model; m=model(); print('Whisper OK:', m.model.device)"
.\.venv\Scripts\python -c "from ucebna.config import has_nvenc; print('NVENC (GPU kódování videa):', has_nvenc())"
Write-Host "Hotovo. Spusť 'claude' v této složce."
