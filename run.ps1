# Run the LangGraph pipeline from the repo root (uses venv Python).
# Usage: .\run.ps1   or   powershell -ExecutionPolicy Bypass -File .\run.ps1

$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

$python = Join-Path $PSScriptRoot "venv\Scripts\python.exe"
if (-not (Test-Path $python)) {
    Write-Host "venv Python not found at: $python" -ForegroundColor Red
    Write-Host "Create it with:  python -m venv venv" -ForegroundColor Yellow
    Write-Host "Then install:    .\venv\Scripts\pip install -r requirements.txt" -ForegroundColor Yellow
    exit 1
}

& $python "graph.py"
exit $LASTEXITCODE
