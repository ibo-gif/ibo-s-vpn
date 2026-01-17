#!/bin/bash
# Скрипт для сборки APK для Android 5.0+

set -e

echo "🔨 Building IBO-S VPN for Android..."

# Проверяем зависимости
echo "📋 Checking dependencies..."

if ! command -v buildozer &> /dev/null; then
    echo "❌ buildozer not found. Installing..."
    pip install buildozer
fi

if ! command -v java &> /dev/null; then
    echo "❌ Java not found. Please install JDK"
    exit 1
fi

# Переходим в директорию android
cd "$(dirname "$0")"

# Запускаем buildozer
echo "📦 Building APK with buildozer..."
buildozer android release

# Проверяем результат
APK_PATH="bin/ibos_vpn-1.0.0-release.apk"

if [ -f "$APK_PATH" ]; then
    FILE_SIZE=$(du -h "$APK_PATH" | cut -f1)
    echo ""
    echo "✅ Successfully built: $APK_PATH"
    echo "   File size: $FILE_SIZE"
    echo ""
    echo "📋 System requirements:"
    echo "   - Android 5.0 (API 21) or later"
    echo "   - ARMv7a or ARM64-v8a processor"
else
    echo "❌ APK file not found at $APK_PATH"
    exit 1
fi
