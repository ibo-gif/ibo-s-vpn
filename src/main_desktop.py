"""
IBO-S VPN - Desktop Application (Windows/Linux)
Работает на Windows 7 и новее
"""

import sys
import os
from pathlib import Path

# Добавляем путь к модулям
sys.path.insert(0, str(Path(__file__).parent))

from vpn_core import VPNClient, VPNConfig

try:
    from tkinter import Tk, Frame, Button, Label, Entry, Text, Scrollbar, END
    from tkinter import ttk, messagebox
    import tkinter.font as tkFont
except ImportError:
    print("Error: tkinter not found. Please install python3-tk")
    sys.exit(1)


class VPNClientGUI:
    """GUI для VPN клиента"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("IBO-S VPN Client")
        self.root.geometry("500x600")
        self.root.resizable(False, False)
        
        # Установка иконки и стиля
        try:
            self.root.iconbitmap(default='vpn.ico' if os.path.exists('vpn.ico') else '')
        except:
            pass
        
        self.config = VPNConfig("vpn.example.com", 1194)
        self.client: VPNClient = None
        
        self._create_widgets()
        self._apply_styles()
        
    def _apply_styles(self):
        """Применить стили"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Цвета для темной темы
        bg_color = '#2b2b2b'
        fg_color = '#ffffff'
        
        style.configure('TFrame', background=bg_color)
        style.configure('TLabel', background=bg_color, foreground=fg_color)
        style.configure('TButton', font=('Arial', 10))
        
    def _create_widgets(self):
        """Создать элементы интерфейса"""
        
        # Главный фрейм
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Заголовок
        title = Label(main_frame, text="IBO-S VPN Client", font=("Arial", 18, "bold"))
        title.pack(pady=10)
        
        subtitle = Label(main_frame, text="Russia VPN | Windows 7+", font=("Arial", 10))
        subtitle.pack()
        
        # Настройки сервера
        settings_frame = ttk.LabelFrame(main_frame, text="Параметры подключения", padding=10)
        settings_frame.pack(fill='x', pady=10)
        
        # Server Address
        Label(settings_frame, text="Адрес сервера:").grid(row=0, column=0, sticky='w', pady=5)
        self.server_entry = Entry(settings_frame, width=40)
        self.server_entry.insert(0, self.config.server_address)
        self.server_entry.grid(row=0, column=1, pady=5)
        
        # Server Port
        Label(settings_frame, text="Порт:").grid(row=1, column=0, sticky='w', pady=5)
        self.port_entry = Entry(settings_frame, width=40)
        self.port_entry.insert(0, str(self.config.server_port))
        self.port_entry.grid(row=1, column=1, pady=5)
        
        # Username
        Label(settings_frame, text="Имя пользователя:").grid(row=2, column=0, sticky='w', pady=5)
        self.username_entry = Entry(settings_frame, width=40)
        self.username_entry.grid(row=2, column=1, pady=5)
        
        # Password
        Label(settings_frame, text="Пароль:").grid(row=3, column=0, sticky='w', pady=5)
        self.password_entry = Entry(settings_frame, width=40, show="*")
        self.password_entry.grid(row=3, column=1, pady=5)
        
        # Кнопки подключения
        button_frame = Frame(main_frame)
        button_frame.pack(pady=15)
        
        self.connect_btn = Button(
            button_frame,
            text="Подключиться",
            command=self.connect,
            width=20,
            height=3,
            bg="#4CAF50",
            fg="white",
            font=("Arial", 12, "bold"),
            cursor="hand2"
        )
        self.connect_btn.pack(side='left', padx=5)
        
        self.disconnect_btn = Button(
            button_frame,
            text="Отключиться",
            command=self.disconnect,
            width=20,
            height=3,
            bg="#f44336",
            fg="white",
            font=("Arial", 12, "bold"),
            cursor="hand2",
            state='disabled'
        )
        self.disconnect_btn.pack(side='left', padx=5)
        
        # Статус
        status_frame = ttk.LabelFrame(main_frame, text="Статус", padding=10)
        status_frame.pack(fill='both', expand=True, pady=10)
        
        self.status_text = Text(status_frame, height=10, width=50, bg="#1e1e1e", fg="#00ff00")
        self.status_text.pack(side='left', fill='both', expand=True)
        
        scrollbar = Scrollbar(status_frame, command=self.status_text.yview)
        scrollbar.pack(side='right', fill='y')
        self.status_text.config(yscrollcommand=scrollbar.set)
        
        # Версия
        version_label = Label(main_frame, text="Version 1.0.0 | Windows 7 or later", font=("Arial", 8))
        version_label.pack(pady=5)
        
    def connect(self):
        """Подключиться к VPN"""
        try:
            # Получаем параметры из полей
            self.config.server_address = self.server_entry.get()
            self.config.server_port = int(self.port_entry.get())
            self.config.username = self.username_entry.get()
            self.config.password = self.password_entry.get()
            
            if not self.config.username or not self.config.password:
                messagebox.showerror("Ошибка", "Заполните все поля")
                return
            
            # Создаем клиент
            self.client = VPNClient(self.config)
            self.client.set_status_callback(self.update_status)
            
            # Пытаемся подключиться
            if self.client.connect():
                self.connect_btn.config(state='disabled')
                self.disconnect_btn.config(state='normal')
                self.server_entry.config(state='readonly')
                self.port_entry.config(state='readonly')
                self.username_entry.config(state='readonly')
                self.password_entry.config(state='readonly')
            else:
                messagebox.showerror("Ошибка подключения", "Не удалось подключиться к серверу")
                
        except ValueError:
            messagebox.showerror("Ошибка", "Некорректный номер порта")
    
    def disconnect(self):
        """Отключиться от VPN"""
        if self.client:
            self.client.disconnect()
            
        self.connect_btn.config(state='normal')
        self.disconnect_btn.config(state='disabled')
        self.server_entry.config(state='normal')
        self.port_entry.config(state='normal')
        self.username_entry.config(state='normal')
        self.password_entry.config(state='normal')
        
        self.update_status("Отключено")
    
    def update_status(self, message: str):
        """Обновить сообщение статуса"""
        self.status_text.insert(END, f"{message}\n")
        self.status_text.see(END)
        self.root.update()


def main():
    root = Tk()
    app = VPNClientGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
