"""
IBO-S VPN - Test Server
Тестовый VPN сервер для разработки
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from src.vpn_core import VPNServer
import time


def main():
    """Запустить тестовый сервер"""
    print("""
╔══════════════════════════════════════╗
║   IBO-S VPN Test Server              ║
║   For Development Only                ║
╚══════════════════════════════════════╝
""")
    
    server = VPNServer("0.0.0.0", 1194)
    server.start()
    
    print("\n✅ Server started!")
    print("   Address: 0.0.0.0:1194")
    print("   Press Ctrl+C to stop\n")
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n\nShutting down...")
        server.stop()
        print("Server stopped")


if __name__ == "__main__":
    main()
