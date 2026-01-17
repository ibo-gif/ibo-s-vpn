# Инструкция по сборке IBO-S VPN

## 🖥️ Сборка Windows EXE (для Windows 7+)

### Требования:
- Python 3.7 или новее
- Windows 7/8/8.1/10/11

### Шаг 1: Установить Python
1. Скачайте Python с python.org
2. При установке отметьте "Add Python to PATH"

### Шаг 2: Подготовить проект
```cmd
cd ibo-s-vpn
pip install -r requirements.txt
```

### Шаг 3: Собрать EXE
Способ 1 - Автоматический (на Windows):
```cmd
build.bat
```

Способ 2 - Ручной (всех платформах):
```cmd
python build.py windows
# или
python windows/build_exe.py
```

### Результат:
- `dist/ibosvpn.exe` - готовое приложение
- Размер: ~80 MB
- Может распространяться отдельно

---

## 📱 Сборка Android APK (для Android 5.0+)

### Требования:
- Linux или macOS (сборка на Windows сложнее)
- Python 3.7+
- Java JDK 8+
- Android SDK (опционально, buildozer установит)
- Buildozer

### Шаг 1: Установить зависимости

#### На Ubuntu/Debian:
```bash
sudo apt-get install -y \
    python3-pip \
    build-essential \
    libssl-dev \
    libffi-dev \
    python3-dev \
    openjdk-11-jdk \
    git

pip install buildozer cython
```

#### На macOS:
```bash
brew install python java
pip install buildozer cython
```

### Шаг 2: Подготовить проект
```bash
cd ibo-s-vpn
pip install -r requirements.txt
```

### Шаг 3: Собрать APK

Способ 1 - Автоматический:
```bash
python build.py android
# или
chmod +x build.sh
./build.sh android
```

Способ 2 - Ручной:
```bash
cd android
bash build_apk.sh
```

### Шаг 4: Подписать APK (опционально для распространения)
```bash
# Создать ключ
keytool -genkey -alias ibos-vpn -keyalg RSA -keysize 2048 -keystore ibos-vpn.keystore

# Подписать APK
jarsigner -verbose -sigalg SHA1withRSA -digestalg SHA1 \
    -keystore ibos-vpn.keystore \
    bin/ibosvpn-1.0.0-release.apk ibos-vpn
```

### Результат:
- `android/bin/ibosvpn-1.0.0-release.apk` - готовое приложение
- Размер: ~40 MB
- Совместимо с Android 5.0+

---

## 🔨 Сборка обоих (Windows + Android)

### На Linux/macOS:
```bash
python build.py all
# или
./build.sh
```

Это соберет оба файла по очереди.

---

## 📦 Распространение

### Windows:
1. Просто распространяйте `ibosvpn.exe`
2. Пользователи могут запустить напрямую
3. Не требуется установка Python

### Android:
1. Отправьте `ibosvpn-1.0.0-release.apk` пользователю
2. На телефоне: Настройки → Безопасность → Неизвестные источники (ВКЛ)
3. Откройте APK файл для установки
4. Или загрузите в Google Play Store

---

## 🐛 Решение проблем

### Windows EXE не работает:
- Убедитесь что Python установлен (`python --version`)
- Проверьте requirements: `pip list | grep -E "kivy|pyinstaller"`
- Удалите папку `build/` и пересоберите

### APK не собирается:
```bash
# Очистить кеш buildozer
rm -rf .buildozer/

# Пересобрать
cd android
bash build_apk.sh
```

### Ошибка Java:
```bash
# Установить JDK 11
sudo apt-get install openjdk-11-jdk

# Установить переменную среды
export JAVA_HOME=/usr/lib/jvm/java-11-openjdk-amd64
```

---

## 📊 Структура сборок

```
dist/
└── ibosvpn.exe          # Windows 7+ приложение

android/bin/
└── ibosvpn-1.0.0-release.apk   # Android 5.0+ приложение
```

---

## 🔄 Обновление версии

1. Отредактируйте версию в файлах:
   - `android/buildozer.spec` - строка `version = 1.0.0`
   - `src/main_*.py` - версия в интерфейсе

2. Пересоберите приложения

3. Распространяйте новые файлы

---

## 📝 Примечания

- EXE файл включает весь Python, поэтому размер ~80 MB
- APK оптимизирован для мобильных устройств
- Оба приложения используют одно ядро (`src/vpn_core.py`)
- Для тестирования используйте эмулятор Android
