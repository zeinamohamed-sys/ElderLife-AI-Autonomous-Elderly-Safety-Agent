$ErrorActionPreference = "Continue"
$Root = Split-Path -Parent $PSScriptRoot
Set-Location $Root
$Python = Join-Path $Root ".venv\Scripts\python.exe"
if (-not (Test-Path $Python)) { Write-Error "Virtual environment missing; run windows-setup.ps1"; exit 1 }
& $Python tests\run_all.py
$TestsExit = $LASTEXITCODE
Push-Location frontend
npm test; $FrontTestExit = $LASTEXITCODE
npm run build; $BuildExit = $LASTEXITCODE
Pop-Location
if ($TestsExit -ne 0 -or $FrontTestExit -ne 0 -or $BuildExit -ne 0) { exit 1 }
Write-Host "All available automated test commands passed. This does not verify webcam or Power BI Desktop."
