#!/bin/bash

# Video Downloader - YouTube & TikTok
# Linux/Mac startup script

echo ""
echo "========================================"
echo "  Video Downloader - YouTube & TikTok"
echo "========================================"
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "[ERROR] Python3 khong duoc cai dat"
    echo "Vui long cai dat Python tu https://python.org"
    exit 1
fi

echo "[OK] Python: $(python3 --version)"

# Create venv if not exists
if [ ! -d "venv" ]; then
    echo "[INFO] Tao moi truong ao..."
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo "[ERROR] Khong the tao moi truong ao"
        exit 1
    fi
fi

# Activate venv
echo "[INFO] Kich hoat moi truong ao..."
source venv/bin/activate

# Install dependencies
echo "[INFO] Kiem tra dependencies..."
pip install -q -r requirements.txt

echo ""
echo "[INFO] Khoi dong server..."
echo "[INFO] Truy cap: http://localhost:5000"
echo "[INFO] Nhan Ctrl+C de dung server"
echo ""

python app.py

echo ""
echo "Server da dung."