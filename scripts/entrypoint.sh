#!/bin/bash

set -e

echo "🚀 Запуск приложения Coffee Chain..."

# Создаем директории для статики если их нет
mkdir -p /app/static
mkdir -p /app/media
mkdir -p /app/logs

# Устанавливаем права
chmod -R 755 /app/static /app/media /app/logs

# Ждем базу данных
if [ -z "$SKIP_DB_WAIT" ]; then
    echo "⏳ Ожидание базы данных..."
    while ! nc -z $POSTGRES_HOST $POSTGRES_PORT 2>/dev/null; do
        sleep 0.5
    done
    echo "✅ База данных доступна"
fi

# Проверяем, можем ли подключиться к базе
echo "🔍 Проверка подключения к базе данных..."
python -c "
import time
import psycopg2
import sys

for i in range(30):
    try:
        conn = psycopg2.connect(
            host='$POSTGRES_HOST',
            port='$POSTGRES_PORT',
            dbname='$POSTGRES_DB',
            user='$POSTGRES_USER',
            password='$POSTGRES_PASSWORD'
        )
        conn.close()
        print('✅ Успешное подключение к базе данных')
        break
    except Exception as e:
        if i == 29:
            print(f'❌ Ошибка подключения к базе: {e}')
            sys.exit(1)
        time.sleep(1)
"

# Применяем миграции
echo "📦 Применение миграций..."
python manage.py makemigrations --noinput || echo "⚠️  makemigrations завершилась с ошибками, продолжаем..."
python manage.py migrate --noinput || echo "⚠️  migrate завершилась с ошибками, продолжаем..."

# Собираем статику (ВАЖНО для Swagger!)
echo "📁 Сбор статических файлов..."
python manage.py collectstatic --noinput --clear || echo "⚠️  collectstatic завершилась с ошибками, продолжаем..."

# Создаем суперпользователя если нет
echo "👑 Проверка суперпользователя..."
python -c "
import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'app.settings')
import django
django.setup()
from django.contrib.auth import get_user_model
User = get_user_model()
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@coffeechain.com', 'admin123')
    print('✅ Суперпользователь создан')
else:
    print('✅ Суперпользователь уже существует')
"

# Создаем тестовые данные
echo "🎲 Создание тестовых данных..."
python /app/scripts/init_db.py || echo "⚠️  Создание тестовых данных завершилось с ошибками, продолжаем..."

# Запускаем сервер
echo "🚀 Запуск Gunicorn..."
exec "$@"