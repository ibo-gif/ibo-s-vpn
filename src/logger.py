"""
VPN Connection Logger
Логирование событий подключения
"""

import logging
import os
from pathlib import Path
from datetime import datetime


def setup_logger(app_name: str = "ibos-vpn"):
    """Установить логирование"""
    
    # Определяем директорию логов
    if os.name == 'nt':  # Windows
        log_dir = Path.home() / "AppData" / "Local" / app_name / "logs"
    else:  # Linux/Android
        log_dir = Path.home() / f".{app_name}" / "logs"
    
    log_dir.mkdir(parents=True, exist_ok=True)
    
    # Логи по датам
    log_file = log_dir / f"vpn_{datetime.now().strftime('%Y-%m-%d')}.log"
    
    # Конфигурация логирования
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_file),
            logging.StreamHandler()
        ]
    )
    
    logger = logging.getLogger(__name__)
    return logger


def get_logger():
    """Получить логгер"""
    return logging.getLogger(__name__)
