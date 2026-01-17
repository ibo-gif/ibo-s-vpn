"""
Скрипт для сборки EXE файла для Windows 7+
Использует PyInstaller
"""

import os
import sys
import subprocess
from pathlib import Path

def build_exe():
    """Собрать EXE для Windows"""
    
    # Определяем пути
    root_dir = Path(__file__).parent.parent
    src_dir = root_dir / "src"
    main_file = src_dir / "main_desktop.py"
    output_dir = root_dir / "dist"
    
    print("🔨 Building IBO-S VPN for Windows...")
    print(f"Root directory: {root_dir}")
    print(f"Main file: {main_file}")
    
    if not main_file.exists():
        print(f"❌ Error: {main_file} not found")
        return False
    
    # Команда для PyInstaller
    # --windowed: создает приложение без консоли
    # --onefile: упаковывает все в один EXE файл
    # --icon: устанавливает иконку
    # --win-private-assemblies: для совместимости с Windows 7
    cmd = [
        sys.executable, "-m", "PyInstaller",
        "--onefile",
        "--windowed",
        "--name", "ibosvpn",
        "--distpath", str(output_dir),
        "--specpath", str(root_dir / "build"),
        "--buildpath", str(root_dir / "build"),
        "--add-data", f"{src_dir}{os.pathsep}src",
        "--hidden-import=tkinter",
        "--win-private-assemblies",
        "--console",
        str(main_file)
    ]
    
    print(f"\n📦 PyInstaller command:")
    print(" ".join(cmd))
    
    # Запускаем PyInstaller
    result = subprocess.run(cmd, cwd=str(root_dir))
    
    if result.returncode == 0:
        exe_path = output_dir / "ibosvpn.exe"
        if exe_path.exists():
            print(f"\n✅ Successfully built: {exe_path}")
            print(f"   File size: {exe_path.stat().st_size / (1024*1024):.2f} MB")
            print(f"\n📋 System requirements:")
            print("   - Windows 7 or later")
            print("   - .NET Framework 3.5+")
            return True
        else:
            print(f"❌ Error: EXE file not found at {exe_path}")
            return False
    else:
        print(f"❌ PyInstaller failed with code {result.returncode}")
        return False


if __name__ == "__main__":
    success = build_exe()
    sys.exit(0 if success else 1)
