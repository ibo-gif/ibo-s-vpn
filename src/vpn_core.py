"""
IBO-S VPN Core Module
Поддержка Windows 7+ и Android 5.0+
"""

import socket
import threading
import struct
import hashlib
import os
import logging
from typing import Optional, Callable

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class VPNConfig:
    """Конфигурация VPN"""
    
    def __init__(self, server_address: str, server_port: int):
        self.server_address = server_address
        self.server_port = server_port
        self.username = ""
        self.password = ""
        self.is_connected = False
        self.mtu = 1500


class VPNClient:
    """VPN клиент для подключения к серверам"""
    
    def __init__(self, config: VPNConfig):
        self.config = config
        self.socket: Optional[socket.socket] = None
        self.is_running = False
        self.thread: Optional[threading.Thread] = None
        self.status_callback: Optional[Callable[[str], None]] = None
        
    def set_status_callback(self, callback: Callable[[str], None]):
        """Установить callback для обновления статуса"""
        self.status_callback = callback
        
    def _update_status(self, status: str):
        """Обновить статус подключения"""
        logger.info(f"Status: {status}")
        if self.status_callback:
            self.status_callback(status)
    
    def connect(self) -> bool:
        """Подключиться к VPN серверу"""
        try:
            self._update_status("Подключение...")
            
            # Создаем сокет
            self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.socket.connect((self.config.server_address, self.config.server_port))
            
            # Отправляем данные аутентификации
            auth_data = self._create_auth_packet()
            self.socket.sendall(auth_data)
            
            # Получаем ответ
            response = self.socket.recv(1024)
            if response == b'OK':
                self.is_running = True
                self.config.is_connected = True
                self._update_status("Подключено ✓")
                
                # Запускаем поток для обработки данных
                self.thread = threading.Thread(target=self._receive_loop, daemon=True)
                self.thread.start()
                return True
            else:
                self._update_status("Ошибка аутентификации")
                return False
                
        except Exception as e:
            logger.error(f"Connection error: {e}")
            self._update_status(f"Ошибка: {str(e)}")
            self.disconnect()
            return False
    
    def disconnect(self):
        """Отключиться от VPN"""
        try:
            self.is_running = False
            self.config.is_connected = False
            if self.socket:
                self.socket.close()
            self._update_status("Отключено")
            logger.info("Disconnected")
        except Exception as e:
            logger.error(f"Disconnect error: {e}")
    
    def _create_auth_packet(self) -> bytes:
        """Создать пакет аутентификации"""
        # Простой формат: VERSION|USERNAME|PASSWORD_HASH
        password_hash = hashlib.sha256(
            self.config.password.encode()
        ).hexdigest()
        
        packet = f"VPN1|{self.config.username}|{password_hash}".encode()
        return packet
    
    def _receive_loop(self):
        """Основной цикл получения данных"""
        buffer = bytearray()
        
        while self.is_running:
            try:
                data = self.socket.recv(4096)
                if not data:
                    self.disconnect()
                    break
                    
                buffer.extend(data)
                
                # Обработка пакетов
                while len(buffer) >= 4:
                    # Читаем размер пакета (первые 4 байта)
                    packet_size = struct.unpack('>I', buffer[:4])[0]
                    
                    if len(buffer) < packet_size + 4:
                        break
                    
                    # Извлекаем пакет
                    packet = buffer[4:4+packet_size]
                    buffer = buffer[4+packet_size:]
                    
                    self._process_packet(packet)
                    
            except Exception as e:
                if self.is_running:
                    logger.error(f"Receive error: {e}")
                    self.disconnect()
    
    def _process_packet(self, packet: bytes):
        """Обработать полученный пакет"""
        # Здесь обработка VPN пакетов
        pass
    
    def send_data(self, data: bytes):
        """Отправить данные через VPN"""
        if self.is_running and self.socket:
            try:
                packet_size = struct.pack('>I', len(data))
                self.socket.sendall(packet_size + data)
            except Exception as e:
                logger.error(f"Send error: {e}")


class VPNServer:
    """Простой VPN сервер для теста"""
    
    def __init__(self, host: str = '0.0.0.0', port: int = 1194):
        self.host = host
        self.port = port
        self.is_running = False
        self.clients = []
        self.server_socket: Optional[socket.socket] = None
        
    def start(self):
        """Запустить сервер"""
        try:
            self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            self.server_socket.bind((self.host, self.port))
            self.server_socket.listen(5)
            
            self.is_running = True
            logger.info(f"VPN Server started on {self.host}:{self.port}")
            
            # Запускаем поток для принятия подключений
            thread = threading.Thread(target=self._accept_loop, daemon=True)
            thread.start()
            
        except Exception as e:
            logger.error(f"Server start error: {e}")
    
    def stop(self):
        """Остановить сервер"""
        self.is_running = False
        if self.server_socket:
            self.server_socket.close()
        logger.info("VPN Server stopped")
    
    def _accept_loop(self):
        """Основной цикл принятия подключений"""
        while self.is_running:
            try:
                client_socket, client_address = self.server_socket.accept()
                logger.info(f"Client connected: {client_address}")
                
                # Читаем данные аутентификации
                auth_data = client_socket.recv(1024)
                
                # Проверяем аутентификацию (упрощенная версия)
                if self._authenticate(auth_data):
                    client_socket.sendall(b'OK')
                    self.clients.append(client_socket)
                else:
                    client_socket.sendall(b'FAIL')
                    client_socket.close()
                    
            except Exception as e:
                if self.is_running:
                    logger.error(f"Accept error: {e}")
    
    def _authenticate(self, auth_data: bytes) -> bool:
        """Проверить аутентификацию клиента"""
        try:
            auth_str = auth_data.decode()
            parts = auth_str.split('|')
            
            if len(parts) == 3 and parts[0] == 'VPN1':
                # Проверяем учетные данные (здесь можно добавить БД)
                return True
            return False
        except:
            return False
