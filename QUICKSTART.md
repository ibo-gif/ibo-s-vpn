# IBO-S VPN - Быстрый старт 🚀

## За 5 минут до готового приложения

### Вариант 1️⃣: Windows EXE (Самый простой)

```bash
# 1. Скачайте репо
git clone https://github.com/ibo-gif/ibo-s-vpn.git
cd ibo-s-vpn

# 2. Установите зависимости
pip install -r requirements.txt

# 3. Соберите EXE
python build.py windows
# или на Windows: build.bat
```

**Результат**: `dist/ibosvpn.exe` готов к распространению! 🎉

---

### Вариант 2️⃣: Android APK

```bash
# 1. На Ubuntu/Debian установите:
sudo apt-get install openjdk-11-jdk build-essential python3-dev

# 2. Скачайте репо
git clone https://github.com/ibo-gif/ibo-s-vpn.git
cd ibo-s-vpn

# 3. Установите зависимости
pip install buildozer cython -r requirements.txt

# 4. Соберите APK
python build.py android
# или: bash build.sh
```

**Результат**: `android/bin/ibosvpn-1.0.0-release.apk` готов! 📱

---

## 📋 Что получится

### Windows EXE
- ✅ Работает на Windows 7, 8, 10, 11
- ✅ Не требует Python на компьютере пользователя
- ✅ Размер: ~80 MB
- ✅ Просто запустить файл

### Android APK
- ✅ Работает на Android 5.0+
- ✅ Совместима с большинством телефонов
- ✅ Размер: ~40 MB
- ✅ Легко распространяется

---

## 🔧 Система сборки

### Автоматическая сборка (рекомендуется)
```bash
python build.py          # Собрать всё (если возможно)
python build.py windows  # Только Windows EXE
python build.py android  # Только Android APK
```

### Ручная сборка
```bash
# Windows
python windows/build_exe.py

# Android
cd android && bash build_apk.sh
```

---

## 📁 Файлы проекта

```
ibo-s-vpn/
├── src/                    # Исходные коды
│   ├── vpn_core.py        # Ядро VPN
│   ├── main_desktop.py    # GUI для Windows
│   └── main_android.py    # GUI для Android
├── windows/               # Сборка Windows
│   └── build_exe.py       # Скрипт сборки EXE
├── android/               # Сборка Android
│   ├── build_apk.sh       # Скрипт сборки APK
│   └── buildozer.spec     # Конфигурация
├── build.py              # Главный скрипт сборки
├── requirements.txt      # Зависимости
└── README.md            # Документация
```

---

## 🎯 Следующие шаги

1. **Для Windows**: Просто отправьте `ibosvpn.exe` пользователю
2. **Для Android**: Отправьте APK или загрузите в Play Store
3. **Кастомизация**: Отредактируйте серверы в `config.py`

---

## 📞 Помощь

- Читайте [BUILD_INSTRUCTIONS.md](BUILD_INSTRUCTIONS.md) для подробных инструкций
- Смотрите [README.md](README.md) для документации

---

**Готово! Ваш VPN готов к использованию! 🎉**
