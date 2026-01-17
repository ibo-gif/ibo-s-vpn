"""
VPN Settings Manager
Управление настройками VPN
"""

import json
import os
from pathlib import Path
from typing import Optional, Dict, Any


class SettingsManager:
    """Менеджер настроек VPN"""
    
    def __init__(self, app_name: str = "ibos-vpn"):
        # Определяем директорию конфига
        if os.name == 'nt':  # Windows
            config_dir = Path.home() / "AppData" / "Local" / app_name
        else:  # Linux/Android
            config_dir = Path.home() / f".{app_name}"
        
        config_dir.mkdir(parents=True, exist_ok=True)
        self.config_file = config_dir / "config.json"
        self.default_settings = {
            "server_address": "vpn.example.com",
            "server_port": 1194,
            "username": "",
            "password": "",
            "auto_connect": False,
            "connect_on_startup": False,
            "mtu": 1500,
            "protocol": "TCP",
            "theme": "dark"
        }
    
    def load_settings(self) -> Dict[str, Any]:
        """Загрузить настройки"""
        if self.config_file.exists():
            try:
                with open(self.config_file, 'r') as f:
                    settings = json.load(f)
                    # Объединяем с настройками по умолчанию
                    return {**self.default_settings, **settings}
            except Exception as e:
                print(f"Error loading settings: {e}")
        
        return self.default_settings
    
    def save_settings(self, settings: Dict[str, Any]):
        """Сохранить настройки"""
        try:
            with open(self.config_file, 'w') as f:
                json.dump(settings, f, indent=2)
        except Exception as e:
            print(f"Error saving settings: {e}")
    
    def get_setting(self, key: str, default: Any = None) -> Any:
        """Получить одну настройку"""
        settings = self.load_settings()
        return settings.get(key, default)
    
    def set_setting(self, key: str, value: Any):
        """Установить одну настройку"""
        settings = self.load_settings()
        settings[key] = value
        self.save_settings(settings)


# Предустановленные серверы
PRESET_SERVERS = {
    "Russia (Moscow)": {
        "address": "vpn-ru-moscow.example.com",
        "port": 1194,
        "country_code": "RU"
    },
    "Russia (Saint Petersburg)": {
        "address": "vpn-ru-spb.example.com",
        "port": 1194,
        "country_code": "RU"
    },
    "Russia (Novosibirsk)": {
        "address": "vpn-ru-novo.example.com",
        "port": 1194,
        "country_code": "RU"
    }
}
