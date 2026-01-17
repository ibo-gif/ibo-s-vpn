#!/bin/bash
# Скрипт для сборки EXE и APK

set -e

echo ""
echo "========================================"
echo "  IBO-S VPN Build System"
echo "  Windows 7+ / Android 5.0+"
echo "========================================"
echo ""

# Проверяем Python
if ! command -v python3 &> /dev/null; then
    echo "[ERROR] Python 3 not found"
    exit 1
fi

echo "[INFO] Installing dependencies..."
pip install -r requirements.txt

# Сборка EXE для Windows
if [ "$1" == "windows" ] || [ -z "$1" ]; then
    echo ""
    echo "[INFO] Building Windows EXE..."
    python3 windows/build_exe.py
fi

# Сборка APK для Android
if [ "$1" == "android" ] || [ -z "$1" ]; then
    echo ""
    echo "[INFO] Building Android APK..."
    bash android/build_apk.sh
fi

echo ""
echo "[SUCCESS] Build completed!"
echo ""
