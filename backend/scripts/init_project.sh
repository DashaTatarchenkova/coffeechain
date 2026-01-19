#!/bin/bash

echo "Запуск бэкенда..."
echo "Ожидание базы данных..."
while ! nc -z db 5432; do 
    echo "База данных не доступна, ожидание..."
    sleep 1
done
echo "База данных доступна"

echo "⏳ Ожидание Redis..."
while ! nc -z redis 6379; do 
    echo "Redis не доступен, ожидание..."
    sleep 1
done
echo "Redis доступен"

echo "⏳ Ожидание RabbitMQ..."
while ! nc -z rabbitmq 15672; do 
    echo "RabbitMQ не доступен, ожидание..."
    sleep 1
done
echo "RabbitMQ доступен"


echo "📦 Применение миграций..."
python manage.py makemigrations --noinput || echo "⚠️  makemigrations завершилась с ошибками"
python manage.py migrate --noinput || echo "⚠️  migrate завершилась с ошибками"

echo "Сбор статических файлов..."
python manage.py collectstatic --noinput --clear || echo "⚠️  collectstatic завершилась с ошибками"

echo "Проверка суперпользователя..."
python manage.py shell -c "
from django.contrib.auth import get_user_model
User = get_user_model()
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@coffee.com', 'admin123')
    print('Суперпользователь создан: admin/admin123')
else:
    print('Суперпользователь уже существует')
" || echo "⚠️  Создание суперпользователя завершилось с ошибками"

echo "Создание тестовых данных..."
if [ -f "../app/seed_data.py" ]; then
    python ../app/seed_data.py || echo "⚠️  Создание тестовых данных завершилось с ошибками"
else
    echo "Файл тестовых данных не найден, пропускаем"
fi

# Суперпользователь: admin / admin123
# Клиент 1: client1 / password123
# Клиент 2: client2 / password123
# Менеджер: manager1 / password123
# Бариста: barista1 / password123
# Кассир: cashier1 / password123

echo "🔧 Проверка Celery подключения..."
python -c "
import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'app.settings')
import django
django.setup()
from kombu import Connection
try:
    conn = Connection('${CELERY_BROKER_URL}')
    conn.connect()
    conn.release()
    print('Celery подключен к RabbitMQ')
except Exception as e:
    print(f'⚠️  Ошибка подключения Celery: {e}')
"

echo "Запуск Gunicorn сервера..."
exec gunicorn app.wsgi:application \
    --bind 0.0.0.0:8000 \
    --workers 3 \
    --timeout 120 \
    --access-logfile - \
    --error-logfile -
