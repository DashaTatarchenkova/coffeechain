FROM python:3.11-slim

WORKDIR /app

# Установка системных зависимостей
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    postgresql-client \
    netcat-openbsd \
    libpq-dev \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# Копирование зависимостей
COPY requirements.txt .
RUN pip install --upgrade pip && pip install --no-cache-dir -r requirements.txt

# Копирование приложения
COPY ./app /app

# Копирование скриптов инициализации
COPY ./scripts /scripts

# Создание необходимых директорий
RUN mkdir -p /app/staticfiles /app/media /app/logs \
    && chmod -R 755 /app/staticfiles /app/media /app/logs \
    && chmod +x /scripts/init_project.sh

EXPOSE 8000

# Команда будет переопределена в docker-compose
CMD ["sh", "/scripts/init_project.sh"]