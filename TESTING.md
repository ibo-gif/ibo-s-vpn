# 🧪 Тестирование IBO-S VPN

## Способ 1️⃣: Тестирование на ПК (без сборки)

### Запустить тестовый сервер

Откройте первый терминал:
```bash
cd /workspaces/ibo-s-vpn
python test_server.py
```

Вывод:
```
╔══════════════════════════════════════╗
║   IBO-S VPN Test Server              ║
║   For Development Only                ║
╚══════════════════════════════════════╝

✅ Server started!
   Address: 0.0.0.0:1194
   Press Ctrl+C to stop
```

### Запустить тестовый клиент

Откройте второй терминал:
```bash
cd /workspaces/ibo-s-vpn
python test_client.py
```

Откроется GUI окно с интерфейсом подключения.

### Тест подключения

1. Введите параметры:
   - Server: `localhost`
   - Port: `1194`
   - Username: `test`
   - Password: `test123`

2. Нажмите "Подключиться"

3. В консоли сервера должно появиться:
   ```
   INFO:vpn_core:Client connected: ('127.0.0.1', XXXXX)
   ```

---

## Способ 2️⃣: Сборка Windows EXE (на Linux)

Для сборки EXE на Linux требуется Wine/Proton, но можно просто подготовить:

```bash
cd /workspaces/ibo-s-vpn

# Установить зависимости
pip install -r requirements.txt

# Запустить сборку (на Windows машине или с Wine)
python build.py windows
```

**Результат**: `dist/IBO-S-VPN.exe` (готов для Windows 7+)

---

## Способ 3️⃣: Сборка Android APK

На Linux/macOS:

```bash
cd /workspaces/ibo-s-vpn

# Установить buildozer
pip install buildozer cython

# Собрать APK
python build.py android
```

**Результат**: `android/bin/ibos_vpn-1.0.0-release.apk`

### Установка на эмулятор Android:
```bash
adb install android/bin/ibos_vpn-1.0.0-release.apk
```

---

## ✅ Список проверок

### Перед сборкой EXE:
- [ ] Python 3.7+ установлен
- [ ] `pip install -r requirements.txt` выполнено успешно
- [ ] Все файлы в `src/` присутствуют
- [ ] Нет синтаксических ошибок в Python

### Перед сборкой APK:
- [ ] buildozer установлен
- [ ] cython установлен
- [ ] Java JDK установлен
- [ ] Android SDK установлен (buildozer установит)

### Функциональные тесты:
- [ ] ✅ GUI открывается без ошибок
- [ ] ✅ Можно ввести параметры сервера
- [ ] ✅ Кнопка "Подключиться" работает
- [ ] ✅ Показывается статус подключения
- [ ] ✅ Можно отключиться

---

## 🐛 Решение проблем при тестировании

### Ошибка: "No module named tkinter"
```bash
# Ubuntu/Debian
sudo apt-get install python3-tk

# Fedora
sudo dnf install python3-tkinter

# macOS
# Уже включено в Python
```

### Ошибка: "ImportError: No module named kivy"
```bash
pip install kivy
```

### Ошибка портов (Address already in use)
```bash
# Смените порт в test_server.py
# Или найдите процесс на порту 1194
netstat -tuln | grep 1194
# И убейте его
kill -9 PID
```

### Ошибка при сборке EXE
```bash
# Очистить кеш
rm -rf build/ dist/ *.spec

# Переустановить PyInstaller
pip install --upgrade pyinstaller

# Попробовать снова
python build.py windows
```

---

## 📊 Результаты тестирования

После успешного прохождения тестов вы получите:

### 1. Windows EXE
```
✅ Размер: ~80 MB
✅ Работает на Windows 7+
✅ Не требует Python
✅ Портативное приложение
```

### 2. Android APK
```
✅ Размер: ~40 MB
✅ Работает на Android 5.0+
✅ Легко устанавливается
✅ Кроссплатформенное (ARMv7/ARM64)
```

---

## 🎯 Готовые команды

### Тестирование локально
```bash
# Терминал 1
python test_server.py

# Терминал 2
python test_client.py
```

### Сборка всего
```bash
python build.py all
```

### Только Windows
```bash
python build.py windows
```

### Только Android (на Linux)
```bash
python build.py android
```

---

## 📝 Документация для пользователей

После сборки создайте документацию для конечных пользователей:

### Для Windows (Windows_Usage.txt):
```
IBO-S VPN для Windows 7+

1. Скачайте IBO-S-VPN.exe
2. Запустите файл
3. Введите параметры сервера
4. Нажмите "Подключиться"
5. Готово!

Системные требования:
- Windows 7 или новее
- Интернет соединение
- 256 MB RAM минимум
```

### Для Android (Android_Usage.txt):
```
IBO-S VPN для Android 5.0+

1. Скачайте ibos_vpn-1.0.0-release.apk
2. На телефоне: Настройки → Безопасность → Неизвестные источники (ВКЛ)
3. Откройте APK файл
4. Нажмите "Установить"
5. Откройте приложение и подключитесь

Системные требования:
- Android 5.0 или новее
- 100 MB свободной памяти
- Интернет соединение
```

---

**Все тесты готовы! Начните с файла `test_client.py` или `test_server.py` 🚀**
