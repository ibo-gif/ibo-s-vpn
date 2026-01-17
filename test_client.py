"""
IBO-S VPN - Desktop Client Tester
Тестирование клиента на ПК
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from main_desktop import main


if __name__ == "__main__":
    main()
