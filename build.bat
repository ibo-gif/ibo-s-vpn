@echo off
REM Скрипт для сборки EXE и APK на Windows

setlocal enabledelayedexpansion

echo.
echo ========================================
echo   IBO-S VPN Build System
echo   Windows 7+ / Android 5.0+
echo ========================================
echo.

REM Проверяем Python
python --version >nul 2>&1
if !errorlevel! neq 0 (
    echo [ERROR] Python not found. Please install Python 3.7+
    pause
    exit /b 1
)

echo [INFO] Installing dependencies...
pip install -r requirements.txt
if !errorlevel! neq 0 (
    echo [ERROR] Failed to install dependencies
    pause
    exit /b 1
)

REM Сборка EXE
echo.
echo [INFO] Building Windows EXE...
python windows\build_exe.py
if !errorlevel! neq 0 (
    echo [ERROR] Failed to build EXE
    pause
    exit /b 1
)

echo.
echo [SUCCESS] Build completed!
echo   - Windows EXE: dist\IBO-S-VPN.exe
echo   - For Android: Use build_apk.sh on Linux/macOS
echo.
pause
