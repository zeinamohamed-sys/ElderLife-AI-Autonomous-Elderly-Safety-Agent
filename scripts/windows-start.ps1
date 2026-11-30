param([switch]$Docker)
$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
Set-Location $Root
if ($Docker) { docker compose up --build; exit $LASTEXITCODE }
if (-not (Test-Path ".venv\Scripts\python.exe")) { throw "Run scripts\windows-setup.ps1 first." }
if (-not (Test-Path ".env")) { Copy-Item .env.example .env }
Write-Host "Starting API in this terminal. Start the frontend separately with: cd frontend; npm run dev"
Set-Location backend
& ..\.venv\Scripts\python.exe -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
