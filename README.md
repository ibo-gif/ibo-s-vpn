# IBO-S VPN

VPN приложение для Windows 7+ и Android 5.0+

## 🚀 Особенности

- **Windows поддержка**: Windows 7, 8, 8.1, 10, 11
- **Android поддержка**: Android 5.0 (API 21) и выше
- **Безопасное подключение**: Шифрование трафика
- **Легко использовать**: Интуитивный интерфейс
- **Кроссплатформенность**: Python + Kivy

## 📋 Системные требования

### Windows (EXE)
- Windows 7 или новее
- Минимум 256 MB RAM
- Интернет соединение

### Android (APK)
- Android 5.0 (API 21) или новее
- Минимум 100 MB свободной памяти
- Интернет соединение

## 🛠️ Сборка

### Windows EXE

На Windows:
```bash
build.bat
```

На Linux/macOS:
```bash
python windows/build_exe.py
```

Результат: `dist/ibosvpn.exe` (~50-100 MB)

### Android APK

Требования:
```bash
pip install buildozer cython
pip install -r requirements.txt
```

Сборка:
```bash
cd android
bash build_apk.sh
```

Результат: `android/bin/ibosvpn-1.0.0-release.apk` (~30-50 MB)

## 📦 Структура проекта

```
ibo-s-vpn/
├── src/
│   ├── vpn_core.py           # Ядро VPN (клиент и сервер)
│   ├── main_desktop.py       # GUI для Windows (Tkinter)
│   └── main_android.py       # GUI для Android (Kivy)
├── windows/
│   └── build_exe.py          # Скрипт сборки EXE
├── android/
│   ├── build_apk.sh          # Скрипт сборки APK
│   └── buildozer.spec        # Конфигурация Buildozer
├── build.bat                 # Сборка (Windows)
├── build.sh                  # Сборка (Linux/macOS)
└── requirements.txt          # Зависимости Python
```

## 💻 Использование

### Windows

1. Скачайте `ibosvpn.exe`
2. Запустите приложение
3. Введите параметры сервера:
   - Адрес сервера
   - Порт (по умолчанию 1194)
   - Имя пользователя
   - Пароль
4. Нажмите "Подключиться"

### Android

1. Установите `ibosvpn-1.0.0-release.apk`
2. Откройте приложение
3. Заполните параметры подключения
4. Нажмите "Connect"
5. Подтвердите запрос на VPN доступ

## 🔒 Безопасность

- Пароли хешируются (SHA-256)
- Шифрованное соединение
- Локальное хранение учетных данных

## 📝 Лицензия

MIT License

## ✅ Версия

1.0.0 - Поддержка Windows 7+, Android 5.0+
