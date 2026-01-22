[app]

# Название приложения
title = Kildear

# Имя пакета (только латинские буквы и точки)
package.name = kildearapp

# Домен (должен быть в формате com.example или org.example)
package.domain = onrender.com

# Версия приложения
version = 1.0

# Автор
author = ADMIN KILDEAR

# Исходный код
source.dir = .
source.main = app.py
source.include_exts = py,png,jpg,jpeg,kv,atlas

# Требования (минимальный набор для начала)
requirements = python3, kivy==2.2.1

# Версия Android
android.api = 31
android.minapi = 21
android.sdk = 24
android.ndk = 23b
android.ndk_api = 21

# Разрешения (если нужно интернет)
android.permissions = INTERNET

# Ориентация экрана
orientation = portrait

# Полный экран
fullscreen = 0

[buildozer]

# Уровень логирования
log_level = 2

# Папка для сборки
build_dir = ./.buildozer

# Папка для бинарников
bin_dir = ./bin