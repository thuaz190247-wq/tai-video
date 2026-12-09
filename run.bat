@echo off
chcp 65001 >nul
title Video Downloader - YouTube ^& TikTok

echo.
echo ========================================
echo   Video Downloader - YouTube & TikTok
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python khong duoc cai dat hoac khong o trong PATH
    echo Vui long cai dat Python tu https://python.org
    pause
    exit /b 1
)

REM Check if virtual environment exists
if not exist venv (
    echo [INFO] Tao moi truong ao...
    python -m venv venv
    if %errorlevel% neq 0 (
        echo [ERROR] Khong the tao moi truong ao
        pause
        exit /b 1
    )
)

echo [INFO] Kich hoat moi truong ao...
call venv\Scripts\activate.bat

echo [INFO] Kiem tra dependencies...
pip install -q -r requirements.txt

echo.
echo [INFO] Khoi dong server...
echo [INFO] Truy cap: http://localhost:5000
echo [INFO] Nhan Ctrl+C de dung server
echo.

python app.py

echo.
echo Server da dung.
pause