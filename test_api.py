#!/usr/bin/env python3
"""
Быстрое тестирование API Coffee Chain System
"""

import requests
import time
import json

BASE_URL = "http://localhost:8000"

def print_success(msg):
    print(f"{msg}")

def print_error(msg):
    print(f"{msg}")

def print_info(msg):
    print(f"{msg}")

def wait_for_service(url, timeout=60):
    """Ожидание доступности сервиса"""
    print_info(f"Ожидание доступности сервиса: {url}")
    
    start_time = time.time()
    while time.time() - start_time < timeout:
        try:
            response = requests.get(url, timeout=2)
            if response.status_code < 500:
                print_success("Сервис доступен!")
                return True
        except:
            pass
        
        print_info("...")
        time.sleep(2)
    
    print_error("Сервис не доступен")
    return False

def test_api():
    """Тестирование API"""
    
    # 1. Проверка health check
    print("\n Тест 1: Health Check")
    try:
        response = requests.get(f"{BASE_URL}/health/", timeout=5)
        if response.status_code == 200:
            print_success(f"Health Check: {response.json()}")
        else:
            print_error(f"Health Check: {response.status_code}")
    except Exception as e:
        print_error(f"Health Check: {e}")
    
    # 2. Аутентификация
    print("\n Тест 2: Аутентификация")
    try:
        response = requests.post(
            f"{BASE_URL}/api/auth/token/",
            json={"username": "admin", "password": "admin123"},
            timeout=10
        )
        
        if response.status_code == 200:
            token = response.json()["access"]
            headers = {"Authorization": f"Bearer {token}"}
            print_success("Аутентификация успешна")
            
            # 3. Тест Orders API
            print("\nТест 3: Orders Service")
            response = requests.get(f"{BASE_URL}/api/orders/orders/", headers=headers, timeout=5)
            print_info(f"Orders API: {response.status_code}")
            
            # 4. Тест Warehouse API
            print("\nТест 4: Warehouse Service")
            response = requests.get(f"{BASE_URL}/api/warehouse/products/", headers=headers, timeout=5)
            print_info(f"Products API: {response.status_code}")
            
            # 5. Тест Finance API
            print("\nТест 5: Finance Service")
            response = requests.get(f"{BASE_URL}/api/finance/coffee-shops/", headers=headers, timeout=5)
            print_info(f"Coffee Shops API: {response.status_code}")
            
        else:
            print_error(f"Ошибка аутентификации: {response.status_code}")
            
    except Exception as e:
        print_error(f"Ошибка: {e}")
    
    # 6. Проверка документации
    print("\nТест 6: Документация")
    endpoints = ["/swagger/", "/admin/", "/metrics/", "/redoc/"]
    
    for endpoint in endpoints:
        try:
            response = requests.get(f"{BASE_URL}{endpoint}", timeout=3)
            print_info(f"{endpoint}: {response.status_code}")
        except:
            print_error(f"{endpoint}: недоступен")

def main():
    print("="*60)
    print("Coffee Chain System - Тестирование API")
    print("="*60)
    
    # Ждем запуска сервисов
    if not wait_for_service(f"{BASE_URL}/health/"):
        print_error("Сервисы не запущены. Запустите: docker-compose up --build")
        return False
    
    # Запускаем тесты
    test_api()
    
    print("\n" + "="*60)
    print("РЕЗЮМЕ:")
    print("="*60)
    print("Доступные сервисы:")
    print(f"  • API:          {BASE_URL}/api/")
    print(f"  • Admin:        {BASE_URL}/admin/")
    print(f"  • Swagger:      {BASE_URL}/swagger/")
    print(f"  • Prometheus:   http://localhost:9090")
    print(f"  • Grafana:      http://localhost:3001")
    print(f"  • pgAdmin:      http://localhost:5050")
    print("\n🔑 Данные для входа:")
    print("  • Django Admin: admin / admin123")
    print("  • Grafana:      admin / admin")
    print("  • pgAdmin:      admin@coffee.com / admin123")
    print("="*60)
    
    return True

if __name__ == "__main__":
    main()
