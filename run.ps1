# Video Downloader - YouTube & TikTok
# PowerShell startup script

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "  Video Downloader - YouTube & TikTok" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

# Check Python
try {
    $pythonVersion = python --version 2>&1
    Write-Host "[OK] Python: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "[ERROR] Python khong duoc cai dat hoac khong o trong PATH" -ForegroundColor Red
    Write-Host "Vui long cai dat Python tu https://python.org" -ForegroundColor Yellow
    Read-Host "Nhan Enter de thoat"
    exit 1
}

# Create venv if not exists
if (-not (Test-Path "venv")) {
    Write-Host "[INFO] Tao moi truong ao..." -ForegroundColor Yellow
    python -m venv venv
    if ($LASTEXITCODE -ne 0) {
        Write-Host "[ERROR] Khong the tao moi truong ao" -ForegroundColor Red
        Read-Host "Nhan Enter de thoat"
        exit 1
    }
}

# Activate venv
Write-Host "[INFO] Kich hoat moi truong ao..." -ForegroundColor Yellow
& venv\Scripts\Activate.ps1

# Install dependencies
Write-Host "[INFO] Kiem tra dependencies..." -ForegroundColor Yellow
pip install -q -r requirements.txt

Write-Host "`n[INFO] Khoi dong server..." -ForegroundColor Green
Write-Host "[INFO] Truy cap: http://localhost:5000" -ForegroundColor Cyan
Write-Host "[INFO] Nhan Ctrl+C de dung server`n" -ForegroundColor Gray

try {
    python app.py
} catch {
    Write-Host "`n[ERROR] $($_.Exception.Message)" -ForegroundColor Red
}

Write-Host "`nServer da dung." -ForegroundColor Gray
Read-Host "Nhan Enter de thoat"