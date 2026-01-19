import os
import sys
import subprocess

def reset_migrations():
    """Удалить все миграции и создать заново"""
    
    print("🗑️  Удаление старых миграций...")
    
    # Удалить все файлы миграций кроме __init__.py
    for root, dirs, files in os.walk('.'):
        if 'migrations' in root:
            for file in files:
                if file != '__init__.py' and file.endswith('.py'):
                    file_path = os.path.join(root, file)
                    os.remove(file_path)
                    print(f"Удален: {file_path}")
    
    print("✅ Миграции удалены")

def create_superuser():
    """Создать суперпользователя"""
    print("👑 Создание суперпользователя...")
    
    from django.contrib.auth import get_user_model
    User = get_user_model()
    
    try:
        User.objects.create_superuser(
            username='admin',
            email='admin@coffee.ru',
            password='admin123'
        )
        print("✅ Суперпользователь создан: admin / admin123")
    except Exception as e:
        print(f"⚠️  Суперпользователь уже существует или ошибка: {e}")


reset_migrations() if input('Что нужно?\n1. Скинуть миграции\n2. Создать суперпользователя\n') == '1' else create_superuser()

