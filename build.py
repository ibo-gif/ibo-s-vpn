#!/usr/bin/env python3
"""
Утилита для быстрой сборки проекта
"""

import sys
import os
import subprocess
import platform
from pathlib import Path


def run_command(cmd, cwd=None):
    """Выполнить команду"""
    print(f"\n▶ {' '.join(cmd)}\n")
    result = subprocess.run(cmd, cwd=cwd)
    return result.returncode == 0


def build_windows_exe():
    """Собрать Windows EXE"""
    print("\n" + "="*50)
    print("  BUILDING WINDOWS EXE")
    print("="*50)
    
    root = Path(__file__).parent
    
    # Проверяем requirements
    print("\n📦 Installing requirements...")
    if not run_command([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], cwd=root):
        print("❌ Failed to install requirements")
        return False
    
    # Запускаем скрипт сборки
    if not run_command([sys.executable, "windows/build_exe.py"], cwd=root):
        print("❌ Failed to build EXE")
        return False
    
    exe_path = root / "dist" / "IBO-S-VPN.exe"
    if exe_path.exists():
        size_mb = exe_path.stat().st_size / (1024*1024)
        print(f"\n✅ EXE built successfully!")
        print(f"   Location: {exe_path}")
        print(f"   Size: {size_mb:.2f} MB")
        return True
    else:
        print(f"❌ EXE not found at {exe_path}")
        return False


def build_android_apk():
    """Собрать Android APK"""
    print("\n" + "="*50)
    print("  BUILDING ANDROID APK")
    print("="*50)
    
    root = Path(__file__).parent
    android_dir = root / "android"
    
    # Проверяем платформу
    if platform.system() == "Windows":
        print("⚠️  Note: APK build requires Linux/macOS")
        print("    You can build it separately on Linux/macOS")
        return False
    
    # Проверяем зависимости
    print("\n📦 Installing buildozer...")
    if not run_command([sys.executable, "-m", "pip", "install", "buildozer", "cython"]):
        print("❌ Failed to install buildozer")
        return False
    
    # Запускаем сборку
    if not run_command(["bash", "build_apk.sh"], cwd=android_dir):
        print("❌ Failed to build APK")
        return False
    
    apk_path = android_dir / "bin" / "ibos_vpn-1.0.0-release.apk"
    if apk_path.exists():
        size_mb = apk_path.stat().st_size / (1024*1024)
        print(f"\n✅ APK built successfully!")
        print(f"   Location: {apk_path}")
        print(f"   Size: {size_mb:.2f} MB")
        return True
    else:
        print(f"❌ APK not found at {apk_path}")
        return False


def main():
    """Главная функция"""
    print("""
╔══════════════════════════════════════╗
║   IBO-S VPN Build Utility v1.0       ║
║   Windows 7+ | Android 5.0+          ║
╚══════════════════════════════════════╝
""")
    
    # Выбираем что собирать
    if len(sys.argv) > 1:
        target = sys.argv[1].lower()
    else:
        print("Options:")
        print("  1. Windows EXE only")
        print("  2. Android APK only")
        print("  3. Both (if possible)")
        choice = input("\nSelect option (1-3): ").strip()
        
        target_map = {"1": "windows", "2": "android", "3": "all"}
        target = target_map.get(choice, "all")
    
    success = True
    
    # Собираем Windows
    if target in ["windows", "all"]:
        if not build_windows_exe():
            success = False
    
    # Собираем Android
    if target in ["android", "all"]:
        if not build_android_apk():
            success = False
    
    # Итоги
    print("\n" + "="*50)
    if success:
        print("✅ ALL BUILD TASKS COMPLETED!")
    else:
        print("⚠️  SOME TASKS FAILED")
    print("="*50 + "\n")
    
    return 0 if success else 1


if __name__ == "__main__":
    sys.exit(main())
