# ElderLife AI — Windows final validation helper
# Run from the repository root in PowerShell: .\scripts\windows-final-validation.ps1
$ErrorActionPreference = 'Continue'
$root = Split-Path -Parent $PSScriptRoot
Set-Location $root
$results = [System.Collections.Generic.List[object]]::new()
function Record($name, $ok, $detail) { $results.Add([pscustomobject]@{Check=$name; Status=if($ok){'PASS'}else{'PENDING/FAIL'}; Detail=$detail}) }

Write-Host "=== ElderLife AI final validation ===" -ForegroundColor Cyan

# Python suites
try {
  python tests/run_all.py
  $ok = ($LASTEXITCODE -eq 0)
  Record 'Python test suites' $ok "exit=$LASTEXITCODE; frontend suite requires complete npm dependencies"
} catch { Record 'Python test suites' $false $_.Exception.Message }

# Frontend install, tests and production build
Push-Location (Join-Path $root 'frontend')
try {
  npm ci --no-audit --no-fund
  $installOk = ($LASTEXITCODE -eq 0)
  if ($installOk) {
    npm test; $testOk = ($LASTEXITCODE -eq 0)
    npm run build; $buildOk = ($LASTEXITCODE -eq 0)
    Record 'Frontend tests' $testOk "npm test exit=$LASTEXITCODE"
    Record 'Frontend production build' $buildOk "npm run build exit=$LASTEXITCODE"
  } else { Record 'Frontend dependencies/tests/build' $false 'npm ci failed or timed out; retry with stable internet' }
} finally { Pop-Location }

# Docker/PostgreSQL deployment
$docker = Get-Command docker -ErrorAction SilentlyContinue
if ($docker) {
  if (!(Test-Path '.env')) { Copy-Item '.env.example' '.env'; Write-Warning 'Created .env from template. Set strong SECRET_KEY, DEVICE_KEY, ADMIN_PASSWORD and POSTGRES_PASSWORD before deployment.' }
  $envText = Get-Content '.env' -Raw
  if ($envText -match 'change-me|dev-secret-change-me|dev-key|admin123') {
    Record 'Docker/PostgreSQL' $false 'Edit .env and replace all demo/default secrets, then rerun this script.'
  } else {
    docker compose config
    if ($LASTEXITCODE -eq 0) {
      docker compose up -d --build
      if ($LASTEXITCODE -eq 0) {
        Start-Sleep -Seconds 12
        try { Invoke-RestMethod 'http://localhost:8000/health' | Out-Null; Record 'Backend health' $true 'GET /health succeeded' }
        catch { Record 'Backend health' $false $_.Exception.Message }
      } else { Record 'Docker/PostgreSQL' $false 'docker compose up failed; inspect build/container logs' }
    } else { Record 'Docker compose config' $false 'docker compose config failed' }
  }
} else { Record 'Docker/PostgreSQL' $false 'Docker Desktop/CLI not installed or not on PATH' }

# Real datasets must be supplied by the project team; synthetic demo data is not accepted here.
$sisfall = Get-ChildItem 'ml/data/raw/sisfall' -Recurse -File -ErrorAction SilentlyContinue | Measure-Object
$casas = Get-ChildItem 'ml/data/raw/casas' -Recurse -File -ErrorAction SilentlyContinue | Measure-Object
$images = Get-ChildItem 'ml/data/raw/fall_images' -Recurse -File -ErrorAction SilentlyContinue | Measure-Object
Record 'SisFall real data' ($sisfall.Count -gt 0) "$($sisfall.Count) files under ml/data/raw/sisfall"
Record 'CASAS real data' ($casas.Count -gt 0) "$($casas.Count) files under ml/data/raw/casas"
Record 'Fall images' ($images.Count -gt 0) "$($images.Count) files under ml/data/raw/fall_images"

# Power BI Desktop and camera require interactive/local hardware steps.
$pbi = Get-Command PBIDesktop -ErrorAction SilentlyContinue
Record 'Power BI Desktop / PBIX' ([bool]$pbi) $(if($pbi){'Power BI Desktop command detected; create and save PBIX from power_bi assets'}else{'Open Power BI Desktop manually; import CSVs, apply Power Query + DAX, save ElderLife-AI.pbix'})
Record 'Webcam' $false 'After API is running, install MediaPipe/OpenCV and run computer_vision/monitor.py with a real elderly_id; confirm frames and event POSTs.'

Write-Host "`n=== Results ===" -ForegroundColor Cyan
$results | Format-Table -AutoSize
$results | Export-Csv 'docs/windows-final-validation-results.csv' -NoTypeInformation -Encoding UTF8
Write-Host "Saved docs/windows-final-validation-results.csv"
