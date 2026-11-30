$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
Set-Location $Root
if (-not (Get-Command python -ErrorAction SilentlyContinue)) { throw "Python 3.10+ is required." }
if (-not (Get-Command npm -ErrorAction SilentlyContinue)) { throw "Node.js and npm are required." }
if (-not (Test-Path ".venv")) { python -m venv .venv }
& .\.venv\Scripts\python.exe -m pip install --upgrade pip
& .\.venv\Scripts\python.exe -m pip install -r backendequirements.txt -r backendequirements-dev.txt
Push-Location frontend
npm ci
Pop-Location
if (-not (Test-Path ".env")) { Copy-Item .env.example .env }
Write-Host "Setup complete. Review .env and set strong SECRET_KEY, DEVICE_KEY and ADMIN_PASSWORD before production."
