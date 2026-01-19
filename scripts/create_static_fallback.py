#!/usr/bin/env python
import os
import shutil
import pkg_resources

def create_static_fallback():
    """Создает fallback статические файлы для Swagger"""
    static_dir = os.path.join(os.path.dirname(__file__), '..', 'static')
    drf_yasg_static = os.path.join(static_dir, 'drf-yasg')
    
    # Создаем директории
    os.makedirs(drf_yasg_static, exist_ok=True)
    os.makedirs(os.path.join(drf_yasg_static, 'swagger-ui-dist'), exist_ok=True)
    
    # Копируем статические файлы из пакета drf-yasg
    try:
        # Получаем путь к статическим файлам drf-yasg
        yasg_path = pkg_resources.resource_filename('drf_yasg', 'static/drf-yasg')
        
        # Копируем файлы
        for item in os.listdir(yasg_path):
            src = os.path.join(yasg_path, item)
            dst = os.path.join(drf_yasg_static, item)
            
            if os.path.isdir(src):
                if os.path.exists(dst):
                    shutil.rmtree(dst)
                shutil.copytree(src, dst)
            else:
                shutil.copy2(src, dst)
        
        print(f"✅ Статические файлы drf-yasg скопированы в {drf_yasg_static}")
        
        # Создаем favicon.ico для избежания 404 ошибок
        favicon_path = os.path.join(static_dir, 'favicon.ico')
        if not os.path.exists(favicon_path):
            with open(favicon_path, 'wb') as f:
                f.write(b'')  # Пустой файл
            print(f"✅ Создан пустой favicon.ico")
            
    except Exception as e:
        print(f"⚠️  Не удалось скопировать статические файлы: {e}")
        print("ℹ️  Django попробует найти их самостоятельно")

if __name__ == '__main__':
    create_static_fallback()