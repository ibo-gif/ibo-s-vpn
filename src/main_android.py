"""
IBO-S VPN - Android Application
Работает на Android 5.0 и новее
Используется Kivy Framework
"""

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from kivy.uix.popup import Popup
from kivy.uix.image import Image
from kivy.garden.matplotlib.backend_kivyagg import FigureCanvasKivyAgg
from kivy.core.window import Window
from kivy.graphics import Color, Rectangle
from kivy.uix.progressbar import ProgressBar

import sys
import os
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from vpn_core import VPNClient, VPNConfig

# Установка размера окна для тестирования на ПК
Window.size = (360, 640)


class VPNAndroidApp(App):
    """Android приложение VPN"""
    
    def build(self):
        self.title = "IBO-S VPN"
        self.config_obj = VPNConfig("vpn.example.com", 1194)
        self.client = None
        self.is_connected = False
        
        # Главный layout
        main_layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        
        # Заголовок
        with main_layout.canvas.before:
            Color(0.2, 0.2, 0.2, 1)
            Rectangle(size=main_layout.size, pos=main_layout.pos)
        
        title = Label(
            text="IBO-S VPN",
            size_hint_y=0.15,
            font_size='24sp',
            bold=True,
            color=(1, 1, 1, 1)
        )
        main_layout.add_widget(title)
        
        subtitle = Label(
            text="Russia VPN | Android 5.0+",
            size_hint_y=0.08,
            font_size='12sp',
            color=(0.8, 0.8, 0.8, 1)
        )
        main_layout.add_widget(subtitle)
        
        # Поле с параметрами
        scroll = ScrollView(size_hint=(1, 0.5))
        settings_layout = GridLayout(
            cols=1,
            spacing=10,
            size_hint_y=None,
            padding=10
        )
        settings_layout.bind(minimum_height=settings_layout.setter('height'))
        
        # Server
        server_label = Label(text="Server Address:", size_hint_y=None, height=30, bold=True)
        settings_layout.add_widget(server_label)
        
        self.server_input = TextInput(
            text="vpn.example.com",
            multiline=False,
            size_hint_y=None,
            height=40,
            background_color=(0.3, 0.3, 0.3, 1),
            foreground_color=(1, 1, 1, 1)
        )
        settings_layout.add_widget(self.server_input)
        
        # Port
        port_label = Label(text="Port:", size_hint_y=None, height=30, bold=True)
        settings_layout.add_widget(port_label)
        
        self.port_input = TextInput(
            text="1194",
            multiline=False,
            size_hint_y=None,
            height=40,
            input_filter='int',
            background_color=(0.3, 0.3, 0.3, 1),
            foreground_color=(1, 1, 1, 1)
        )
        settings_layout.add_widget(self.port_input)
        
        # Username
        user_label = Label(text="Username:", size_hint_y=None, height=30, bold=True)
        settings_layout.add_widget(user_label)
        
        self.username_input = TextInput(
            multiline=False,
            size_hint_y=None,
            height=40,
            background_color=(0.3, 0.3, 0.3, 1),
            foreground_color=(1, 1, 1, 1)
        )
        settings_layout.add_widget(self.username_input)
        
        # Password
        pass_label = Label(text="Password:", size_hint_y=None, height=30, bold=True)
        settings_layout.add_widget(pass_label)
        
        self.password_input = TextInput(
            password=True,
            multiline=False,
            size_hint_y=None,
            height=40,
            background_color=(0.3, 0.3, 0.3, 1),
            foreground_color=(1, 1, 1, 1)
        )
        settings_layout.add_widget(self.password_input)
        
        scroll.add_widget(settings_layout)
        main_layout.add_widget(scroll)
        
        # Кнопки
        button_layout = BoxLayout(size_hint_y=0.2, spacing=10)
        
        self.connect_btn = Button(
            text="Connect",
            background_color=(0.2, 0.7, 0.2, 1)
        )
        self.connect_btn.bind(on_press=self.on_connect)
        button_layout.add_widget(self.connect_btn)
        
        self.disconnect_btn = Button(
            text="Disconnect",
            background_color=(0.7, 0.2, 0.2, 1),
            disabled=True
        )
        self.disconnect_btn.bind(on_press=self.on_disconnect)
        button_layout.add_widget(self.disconnect_btn)
        
        main_layout.add_widget(button_layout)
        
        # Статус
        status_label = Label(
            text="Status:",
            size_hint_y=0.08,
            font_size='12sp',
            bold=True
        )
        main_layout.add_widget(status_label)
        
        self.status_label = Label(
            text="Disconnected",
            size_hint_y=0.1,
            font_size='14sp',
            bold=True,
            color=(1, 0, 0, 1)
        )
        main_layout.add_widget(self.status_label)
        
        return main_layout
    
    def on_connect(self, instance):
        """Обработчик нажатия кнопки подключения"""
        try:
            # Получаем параметры
            server = self.server_input.text
            port = int(self.port_input.text)
            username = self.username_input.text
            password = self.password_input.text
            
            if not username or not password:
                self.show_error("Please fill all fields")
                return
            
            # Обновляем конфигурацию
            self.config_obj.server_address = server
            self.config_obj.server_port = port
            self.config_obj.username = username
            self.config_obj.password = password
            
            # Создаем клиент
            self.client = VPNClient(self.config_obj)
            self.client.set_status_callback(self.update_status)
            
            # Подключаемся
            if self.client.connect():
                self.is_connected = True
                self.connect_btn.disabled = True
                self.disconnect_btn.disabled = False
                self.server_input.disabled = True
                self.port_input.disabled = True
                self.username_input.disabled = True
                self.password_input.disabled = True
            else:
                self.show_error("Connection failed")
                
        except ValueError:
            self.show_error("Invalid port number")
        except Exception as e:
            self.show_error(f"Error: {str(e)}")
    
    def on_disconnect(self, instance):
        """Обработчик нажатия кнопки отключения"""
        if self.client:
            self.client.disconnect()
        
        self.is_connected = False
        self.connect_btn.disabled = False
        self.disconnect_btn.disabled = True
        self.server_input.disabled = False
        self.port_input.disabled = False
        self.username_input.disabled = False
        self.password_input.disabled = False
        
        self.update_status("Disconnected")
    
    def update_status(self, message: str):
        """Обновить статус"""
        self.status_label.text = message
        
        if "Connected" in message or "Подключено" in message:
            self.status_label.color = (0, 1, 0, 1)
        else:
            self.status_label.color = (1, 0, 0, 1)
    
    def show_error(self, message: str):
        """Показать ошибку"""
        popup = Popup(
            title='Error',
            content=Label(text=message),
            size_hint=(0.9, 0.3)
        )
        popup.open()


if __name__ == '__main__':
    VPNAndroidApp().run()
