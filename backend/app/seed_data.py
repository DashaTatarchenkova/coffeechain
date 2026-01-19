#!/usr/bin/env python
"""
Скрипт для заполнения базы данных тестовыми данными
Запуск: python seed_data.py
"""

import os
import sys
import django
import random
from datetime import datetime, timedelta
from decimal import Decimal
import uuid

# Настройка окружения Django
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'app.settings')
django.setup()

# Импорт моделей
from cities.models import City
from regions.models import Region
from users.models import CustomUser
from clients.models import Client
from suppliers.models import Supplier, SupplierProduct
from products.models import ProductCategory, Product, ProductPriceHistory
from recipes.models import Recipe, ProductsList
from coffeeshops.models import CoffeeShop, CoffeeShopSettings
from staff.models import Staff, StaffSchedule
from orders.models import Order, OrderItem
from purchases.models import Purchase, PurchaseItem
from organization.models import Organization, NetworkSettings

def create_superuser():
    """Создание суперпользователя"""
    print("Создание суперпользователя...")
    
    # Проверяем, существует ли уже суперпользователь
    if not CustomUser.objects.filter(is_superuser=True).exists():
        try:
            user = CustomUser.objects.create_superuser(
                username='admin',
                email='admin@coffeechain.ru',
                password='admin123',
                user_type='admin',
                phone='+79998887766',
                first_name='Администратор',
                last_name='Системы'
            )
            print(f"✓ Создан суперпользователь: {user.username}")
        except Exception as e:
            print(f"✗ Ошибка при создании суперпользователя: {e}")
    else:
        print("✓ Суперпользователь уже существует")

def create_cities():
    """Создание городов"""
    print("\nСоздание городов...")
    
    cities_data = [
        {
            'city_code': 'MOS',
            'name': 'Москва',
            'country': 'Россия',
            'timezone': 'Europe/Moscow',
            'currency': 'RUB',
            'regional_phone': '+74951234567'
        },
        {
            'city_code': 'SPB',
            'name': 'Санкт-Петербург',
            'country': 'Россия',
            'timezone': 'Europe/Moscow',
            'currency': 'RUB',
            'regional_phone': '+78121234567'
        },
        {
            'city_code': 'EKB',
            'name': 'Екатеринбург',
            'country': 'Россия',
            'timezone': 'Asia/Yekaterinburg',
            'currency': 'RUB',
            'regional_phone': '+73431234567'
        }
    ]
    
    created = 0
    for city_data in cities_data:
        city, created_flag = City.objects.get_or_create(
            city_code=city_data['city_code'],
            defaults=city_data
        )
        if created_flag:
            created += 1
            print(f"✓ Создан город: {city.name}")
    
    print(f"Создано городов: {created}")

def create_regions():
    """Создание районов"""
    print("\nСоздание районов...")
    
    # Получаем существующие города
    moscow = City.objects.get(city_code='MOS')
    spb = City.objects.get(city_code='SPB')
    ekb = City.objects.get(city_code='EKB')
    
    regions_data = [
        # Москва
        {'region_code': 'MOS-CENT', 'name': 'Центр', 'city': moscow, 'region_type': 'central'},
        {'region_code': 'MOS-TVER', 'name': 'Тверской', 'city': moscow, 'region_type': 'business'},
        {'region_code': 'MOS-ARBAT', 'name': 'Арбат', 'city': moscow, 'region_type': 'central'},
        {'region_code': 'MOS-SVAO', 'name': 'СВАО', 'city': moscow, 'region_type': 'residential'},
        
        # Санкт-Петербург
        {'region_code': 'SPB-CENTR', 'name': 'Центральный', 'city': spb, 'region_type': 'central'},
        {'region_code': 'SPB-VAS', 'name': 'Василеостровский', 'city': spb, 'region_type': 'residential'},
        
        # Екатеринбург
        {'region_code': 'EKB-CENTR', 'name': 'Центр', 'city': ekb, 'region_type': 'central'},
        {'region_code': 'EKB-VIZ', 'name': 'ВИЗ', 'city': ekb, 'region_type': 'residential'},
    ]
    
    created = 0
    for region_data in regions_data:
        region, created_flag = Region.objects.get_or_create(
            region_code=region_data['region_code'],
            defaults=region_data
        )
        if created_flag:
            created += 1
            print(f"✓ Создан район: {region.name} ({region.city.name})")
    
    print(f"Создано районов: {created}")

def create_users():
    """Создание тестовых пользователей"""
    print("\nСоздание пользователей...")
    
    users_data = [
        # Клиенты
        {'username': 'client1', 'email': 'client1@mail.ru', 'password': 'password123', 
         'user_type': 'client', 'phone': '+79111111111', 'first_name': 'Иван', 'last_name': 'Петров'},
        {'username': 'client2', 'email': 'client2@mail.ru', 'password': 'password123',
         'user_type': 'client', 'phone': '+79112222222', 'first_name': 'Мария', 'last_name': 'Сидорова'},
        
        # Сотрудники
        {'username': 'manager1', 'email': 'manager1@coffee.ru', 'password': 'password123',
         'user_type': 'staff', 'phone': '+79113333333', 'first_name': 'Алексей', 'last_name': 'Иванов'},
        {'username': 'barista1', 'email': 'barista1@coffee.ru', 'password': 'password123',
         'user_type': 'staff', 'phone': '+79114444444', 'first_name': 'Анна', 'last_name': 'Кузнецова'},
        {'username': 'cashier1', 'email': 'cashier1@coffee.ru', 'password': 'password123',
         'user_type': 'staff', 'phone': '+79115555555', 'first_name': 'Дмитрий', 'last_name': 'Смирнов'},
    ]
    
    created = 0
    for user_data in users_data:
        if not CustomUser.objects.filter(username=user_data['username']).exists():
            user = CustomUser.objects.create_user(
                username=user_data['username'],
                email=user_data['email'],
                password=user_data['password'],
                user_type=user_data['user_type'],
                phone=user_data['phone'],
                first_name=user_data['first_name'],
                last_name=user_data['last_name']
            )
            created += 1
            print(f"✓ Создан пользователь: {user.username} ({user.get_user_type_display()})")
    
    print(f"Создано пользователей: {created}")

def create_clients():
    """Создание клиентов"""
    print("\nСоздание клиентов...")
    
    # Получаем пользователей-клиентов
    user1 = CustomUser.objects.get(username='client1')
    user2 = CustomUser.objects.get(username='client2')
    
    clients_data = [
        {
            'name': 'Иван Петров',
            'user': user1,
            'phone': '+79111111111',
            'email': 'client1@mail.ru',
            'status': 'is_active'
        },
        {
            'name': 'Мария Сидорова',
            'user': user2,
            'phone': '+79112222222',
            'email': 'client2@mail.ru',
            'status': 'is_active'
        }
    ]
    
    created = 0
    for client_data in clients_data:
        # Генерируем client_id вручную для тестовых данных
        if not Client.objects.filter(name=client_data['name']).exists():
            last_client = Client.objects.order_by('-client_id').first()
            if last_client and last_client.client_id:
                try:
                    current_num = int(last_client.client_id.split('-')[-1])
                    next_num = current_num + 1
                except:
                    next_num = 1
            else:
                next_num = 1
            
            client_data['client_id'] = f"CLI-{next_num:06d}"
            
            client = Client.objects.create(**client_data)
            created += 1
            print(f"✓ Создан клиент: {client.name} ({client.client_id})")
    
    print(f"Создано клиентов: {created}")

def create_suppliers():
    """Создание поставщиков"""
    print("\nСоздание поставщиков...")
    
    suppliers_data = [
        {
            'name': 'Кофейные зерна ООО',
            'supplier_type': 'wholesaler',
            'phone': '+78001234567',
            'email': 'coffee@supplier.ru',
            'address': 'Москва, ул. Поставщиков, 1',
            'country': 'Россия',
            'payment_terms': '30 дней',
            'delivery_time_days': 3
        },
        {
            'name': 'Молочные продукты АО',
            'supplier_type': 'manufacturer',
            'phone': '+78002345678',
            'email': 'milk@supplier.ru',
            'address': 'Московская область, г. Дмитров, ул. Молочная, 5',
            'country': 'Россия',
            'payment_terms': '14 дней',
            'delivery_time_days': 2
        },
        {
            'name': 'Сахар и сиропы ИП',
            'supplier_type': 'distributor',
            'phone': '+78003456789',
            'email': 'sugar@supplier.ru',
            'address': 'Санкт-Петербург, ул. Сладкая, 10',
            'country': 'Россия',
            'payment_terms': 'Предоплата',
            'delivery_time_days': 5
        }
    ]
    
    created = 0
    for supplier_data in suppliers_data:
        if not Supplier.objects.filter(name=supplier_data['name']).exists():
            supplier = Supplier.objects.create(**supplier_data)
            created += 1
            print(f"✓ Создан поставщик: {supplier.name}")
    
    print(f"Создано поставщиков: {created}")

def create_product_categories():
    """Создание категорий продуктов"""
    print("\nСоздание категорий продуктов...")
    
    categories_data = [
        {'category_code': 'COFFEE', 'name': 'Кофейные зерна', 'product_type': 'raw_material'},
        {'category_code': 'MILK', 'name': 'Молочные продукты', 'product_type': 'raw_material'},
        {'category_code': 'SYRUP', 'name': 'Сиропы', 'product_type': 'raw_material'},
        {'category_code': 'TEA', 'name': 'Чай', 'product_type': 'raw_material'},
        {'category_code': 'PASTRY', 'name': 'Выпечка', 'product_type': 'raw_material'},
        {'category_code': 'CUP', 'name': 'Стаканы', 'product_type': 'packaging'},
        {'category_code': 'NAP', 'name': 'Салфетки', 'product_type': 'consumables'},
    ]
    
    created = 0
    for cat_data in categories_data:
        category, created_flag = ProductCategory.objects.get_or_create(
            category_code=cat_data['category_code'],
            defaults=cat_data
        )
        if created_flag:
            created += 1
            print(f"✓ Создана категория: {category.name}")
    
    print(f"Создано категорий: {created}")

def create_products():
    """Создание продуктов"""
    print("\nСоздание продуктов...")
    
    # Получаем категории
    coffee_cat = ProductCategory.objects.get(category_code='COFFEE')
    milk_cat = ProductCategory.objects.get(category_code='MILK')
    syrup_cat = ProductCategory.objects.get(category_code='SYRUP')
    tea_cat = ProductCategory.objects.get(category_code='TEA')
    pastry_cat = ProductCategory.objects.get(category_code='PASTRY')
    cup_cat = ProductCategory.objects.get(category_code='CUP')
    nap_cat = ProductCategory.objects.get(category_code='NAP')
    
    products_data = [
        # Кофе
        {
            'name': 'Кофейные зерна Arabica',
            'category': coffee_cat,
            'product_code': 'COFFEE-0001',
            'purchase_price': Decimal('1500.00'),
            'amount': Decimal('100.000'),
            'unit': 'кг',
            'min_stock_level': Decimal('10.000'),
            'reorder_point': Decimal('20.000'),
            'barcode': '1234567890123'
        },
        {
            'name': 'Кофейные зерна Robusta',
            'category': coffee_cat,
            'product_code': 'COFFEE-0002',
            'purchase_price': Decimal('1200.00'),
            'amount': Decimal('80.000'),
            'unit': 'кг',
            'min_stock_level': Decimal('8.000'),
            'reorder_point': Decimal('15.000'),
            'barcode': '1234567890124'
        },
        
        # Молочные продукты
        {
            'name': 'Молоко 3.2%',
            'category': milk_cat,
            'product_code': 'MILK-0001',
            'purchase_price': Decimal('80.00'),
            'amount': Decimal('200.000'),
            'unit': 'л',
            'min_stock_level': Decimal('50.000'),
            'reorder_point': Decimal('100.000'),
            'is_perishable': True,
            'shelf_life_days': 5,
            'barcode': '1234567890125'
        },
        {
            'name': 'Сливки 20%',
            'category': milk_cat,
            'product_code': 'MILK-0002',
            'purchase_price': Decimal('120.00'),
            'amount': Decimal('50.000'),
            'unit': 'л',
            'min_stock_level': Decimal('10.000'),
            'reorder_point': Decimal('20.000'),
            'is_perishable': True,
            'shelf_life_days': 7,
            'barcode': '1234567890126'
        },
        
        # Сиропы
        {
            'name': 'Сироп ванильный',
            'category': syrup_cat,
            'product_code': 'SYRUP-0001',
            'purchase_price': Decimal('300.00'),
            'amount': Decimal('30.000'),
            'unit': 'л',
            'min_stock_level': Decimal('5.000'),
            'reorder_point': Decimal('10.000'),
            'barcode': '1234567890127'
        },
        {
            'name': 'Сироп карамельный',
            'category': syrup_cat,
            'product_code': 'SYRUP-0002',
            'purchase_price': Decimal('320.00'),
            'amount': Decimal('25.000'),
            'unit': 'л',
            'min_stock_level': Decimal('5.000'),
            'reorder_point': Decimal('10.000'),
            'barcode': '1234567890128'
        },
        
        # Чай
        {
            'name': 'Чай черный цейлонский',
            'category': tea_cat,
            'product_code': 'TEA-0001',
            'purchase_price': Decimal('800.00'),
            'amount': Decimal('20.000'),
            'unit': 'кг',
            'min_stock_level': Decimal('2.000'),
            'reorder_point': Decimal('5.000'),
            'barcode': '1234567890129'
        },
        
        # Выпечка
        {
            'name': 'Круассан шоколадный',
            'category': pastry_cat,
            'product_code': 'PASTRY-0001',
            'purchase_price': Decimal('45.00'),
            'amount': Decimal('100'),
            'unit': 'шт',
            'min_stock_level': Decimal('20'),
            'reorder_point': Decimal('50'),
            'is_perishable': True,
            'shelf_life_days': 2,
            'barcode': '1234567890130'
        },
        
        # Упаковка
        {
            'name': 'Стакан 350 мл',
            'category': cup_cat,
            'product_code': 'CUP-0001',
            'purchase_price': Decimal('5.00'),
            'amount': Decimal('1000'),
            'unit': 'шт',
            'min_stock_level': Decimal('200'),
            'reorder_point': Decimal('500'),
            'barcode': '1234567890131'
        },
        
        # Расходные материалы
        {
            'name': 'Салфетки бумажные',
            'category': nap_cat,
            'product_code': 'NAP-0001',
            'purchase_price': Decimal('120.00'),
            'amount': Decimal('500'),
            'unit': 'пачка',
            'min_stock_level': Decimal('50'),
            'reorder_point': Decimal('100'),
            'barcode': '1234567890132'
        },
    ]
    
    created = 0
    for product_data in products_data:
        if not Product.objects.filter(product_code=product_data['product_code']).exists():
            product = Product.objects.create(**product_data)
            
            # Создаем историю цен
            ProductPriceHistory.objects.create(
                product=product,
                purchase_price=product.purchase_price,
                effective_date=datetime.now().date()
            )
            
            created += 1
            print(f"✓ Создан продукт: {product.name}")
    
    print(f"Создано продуктов: {created}")

def create_recipes():
    """Создание рецептов"""
    print("\nСоздание рецептов...")
    
    # Получаем продукты для рецептов
    arabica = Product.objects.get(product_code='COFFEE-0001')
    milk = Product.objects.get(product_code='MILK-0001')
    vanilla_syrup = Product.objects.get(product_code='SYRUP-0001')
    caramel_syrup = Product.objects.get(product_code='SYRUP-0002')
    tea = Product.objects.get(product_code='TEA-0001')
    croissant = Product.objects.get(product_code='PASTRY-0001')
    
    recipes_data = [
        {
            'recipe_name': 'Эспрессо',
            'category': 'coffee',
            'subcategory': 'espresso',
            'description': 'Классический крепкий кофе',
            'price': Decimal('150.00'),
            'cost': Decimal('40.00'),
            'preparation_time': 3,
            'is_available': True
        },
        {
            'recipe_name': 'Капучино',
            'category': 'coffee',
            'subcategory': 'milk',
            'description': 'Кофе с молочной пенкой',
            'price': Decimal('220.00'),
            'cost': Decimal('65.00'),
            'preparation_time': 5,
            'is_available': True
        },
        {
            'recipe_name': 'Латте',
            'category': 'coffee',
            'subcategory': 'milk',
            'description': 'Нежный кофе с большим количеством молока',
            'price': Decimal('240.00'),
            'cost': Decimal('70.00'),
            'preparation_time': 5,
            'is_available': True
        },
        {
            'recipe_name': 'Американо',
            'category': 'coffee',
            'subcategory': 'espresso',
            'description': 'Эспрессо с добавлением горячей воды',
            'price': Decimal('180.00'),
            'cost': Decimal('45.00'),
            'preparation_time': 4,
            'is_available': True
        },
        {
            'recipe_name': 'Чай черный',
            'category': 'tea',
            'subcategory': 'black',
            'description': 'Классический черный чай',
            'price': Decimal('120.00'),
            'cost': Decimal('30.00'),
            'preparation_time': 3,
            'is_available': True
        },
        {
            'recipe_name': 'Круассан',
            'category': 'pastries',
            'subcategory': 'croissant',
            'description': 'Свежий шоколадный круассан',
            'price': Decimal('90.00'),
            'cost': Decimal('45.00'),
            'preparation_time': 1,
            'is_available': True
        },
    ]
    
    created = 0
    for recipe_data in recipes_data:
        if not Recipe.objects.filter(recipe_name=recipe_data['recipe_name']).exists():
            recipe = Recipe.objects.create(**recipe_data)
            created += 1
            print(f"✓ Создан рецепт: {recipe.recipe_name}")
    
    print(f"Создано рецептов: {created}")
    
    # Добавляем ингредиенты к рецептам
    print("\nДобавление ингредиентов к рецептам...")
    
    recipes = {
        'Эспрессо': Recipe.objects.get(recipe_name='Эспрессо'),
        'Капучино': Recipe.objects.get(recipe_name='Капучино'),
        'Латте': Recipe.objects.get(recipe_name='Латте'),
        'Американо': Recipe.objects.get(recipe_name='Американо'),
        'Чай черный': Recipe.objects.get(recipe_name='Чай черный'),
        'Круассан': Recipe.objects.get(recipe_name='Круассан'),
    }
    
    # Ингредиенты для каждого рецепта
    ingredients_data = [
        # Эспрессо
        {'recipe': recipes['Эспрессо'], 'product': arabica, 'quantity': Decimal('0.018'), 'unit': 'кг'},
        
        # Капучино
        {'recipe': recipes['Капучино'], 'product': arabica, 'quantity': Decimal('0.018'), 'unit': 'кг'},
        {'recipe': recipes['Капучино'], 'product': milk, 'quantity': Decimal('0.150'), 'unit': 'л'},
        
        # Латте
        {'recipe': recipes['Латте'], 'product': arabica, 'quantity': Decimal('0.018'), 'unit': 'кг'},
        {'recipe': recipes['Латте'], 'product': milk, 'quantity': Decimal('0.250'), 'unit': 'л'},
        
        # Американо
        {'recipe': recipes['Американо'], 'product': arabica, 'quantity': Decimal('0.018'), 'unit': 'кг'},
        
        # Чай черный
        {'recipe': recipes['Чай черный'], 'product': tea, 'quantity': Decimal('0.005'), 'unit': 'кг'},
        
        # Круассан
        {'recipe': recipes['Круассан'], 'product': croissant, 'quantity': Decimal('1'), 'unit': 'шт'},
    ]
    
    for ing_data in ingredients_data:
        ProductsList.objects.get_or_create(
            recipe=ing_data['recipe'],
            product=ing_data['product'],
            defaults={
                'product_name': ing_data['product'].name,
                'product_unit': ing_data['product'].unit,
                'quantity': ing_data['quantity'],
                'unit': ing_data['unit'],
                'unit_cost': ing_data['product'].purchase_price
            }
        )
    
    print("✓ Ингредиенты добавлены к рецептам")

def create_coffee_shops():
    """Создание кофеен"""
    print("\nСоздание кофеен...")
    
    # Получаем регионы
    # Mosckow
    moscow_cent = Region.objects.get(region_code='MOS-CENT')
    moscow_tver = Region.objects.get(region_code='MOS-TVER')
    spb_centr = Region.objects.get(region_code='SPB-CENTR')
    # Ekaterinburg
    ekb_viz = Region.objects.get(region_code='EKB-VIZ')
    ekb_centr = Region.objects.get(region_code='EKB-CENTR')
    
    shops_data = [
        {
            'name': 'Кофейня на Тверской',
            'region': moscow_tver,
            'address': 'Москва, ул. Тверская, 10',
            'phone': '+74950001111',
            'email': 'tverskaya@coffee.ru',
            'status': 'active',
            'total_area': Decimal('85.50'),
            'kitchen_area': Decimal('25.00'),
            'monthly_target': Decimal('1500000.00'),
            'opened_at': datetime.now().date() - timedelta(days=365)
        },
        {
            'name': 'Кофейня в центре',
            'region': moscow_cent,
            'address': 'Москва, ул. Арбат, 25',
            'phone': '+74950002222',
            'email': 'arbat@coffee.ru',
            'status': 'active',
            'total_area': Decimal('120.00'),
            'kitchen_area': Decimal('35.00'),
            'monthly_target': Decimal('2000000.00'),
            'opened_at': datetime.now().date() - timedelta(days=180)
        },
        {
            'name': 'Кофейня в Санкт-Петербурге',
            'region': spb_centr,
            'address': 'Санкт-Петербург, Невский пр., 50',
            'phone': '+78120003333',
            'email': 'spb@coffee.ru',
            'status': 'active',
            'total_area': Decimal('95.00'),
            'kitchen_area': Decimal('28.00'),
            'monthly_target': Decimal('1200000.00'),
            'opened_at': datetime.now().date() - timedelta(days=90)
        },
        # Екатеринбург
        {
            'name': 'Кофейня в центре Екатеринбурга',
            'region': ekb_centr,
            'address': 'Екатеринбург, ул. Ленина, 50',
            'phone': '+73431234567',
            'email': 'ekb-center@coffee.ru',
            'status': 'active',
            'total_area': Decimal('90.00'),
            'kitchen_area': Decimal('25.00'),
            'monthly_target': Decimal('900000.00'),
            'opened_at': datetime.now().date() - timedelta(days=150)
        },
        {
            'name': 'Кофейня на ВИЗе',
            'region': ekb_viz,
            'address': 'Екатеринбург, ул. Кирова, 28',
            'phone': '+73431234568',
            'email': 'ekb-viz@coffee.ru',
            'status': 'active',
            'total_area': Decimal('75.00'),
            'kitchen_area': Decimal('20.00'),
            'monthly_target': Decimal('750000.00'),
            'opened_at': datetime.now().date() - timedelta(days=100)
        },
        {
            'name': 'Кофейня Уралмаш',
            'region': ekb_viz,
            'address': 'Екатеринбург, ул. Машиностроителей, 19',
            'phone': '+73431234569',
            'email': 'uralmash@coffee.ru',
            'status': 'active',
            'total_area': Decimal('85.00'),
            'kitchen_area': Decimal('24.00'),
            'monthly_target': Decimal('850000.00'),
            'opened_at': datetime.now().date() - timedelta(days=80)
        },
        {
            'name': 'Кофейня Академическая',
            'region': ekb_centr,
            'address': 'Екатеринбург, ул. Студенческая, 3',
            'phone': '+73431234570',
            'email': 'academic@coffee.ru',
            'status': 'active',
            'total_area': Decimal('65.00'),
            'kitchen_area': Decimal('18.00'),
            'monthly_target': Decimal('600000.00'),
            'opened_at': datetime.now().date() - timedelta(days=50)
        },
        {
            'name': 'Кофейня в Екатеринбург-Сити',
            'region': ekb_centr,
            'address': 'Екатеринбург, ул. Бориса Ельцина, 1',
            'phone': '+73431234571',
            'email': 'ekb-city@coffee.ru',
            'status': 'active',
            'total_area': Decimal('120.00'),
            'kitchen_area': Decimal('32.00'),
            'monthly_target': Decimal('1100000.00'),
            'opened_at': datetime.now().date() - timedelta(days=30)
        },
    ]
    
    created = 0
    for shop_data in shops_data:
        # Проверяем по названию и адресу
        if not CoffeeShop.objects.filter(name=shop_data['name'], address=shop_data['address']).exists():
            shop = CoffeeShop.objects.create(**shop_data)
            
            # Создаем настройки для кофейни
            CoffeeShopSettings.objects.create(
                coffee_shop=shop,
                tax_rate=Decimal('20.00'),
                service_charge=Decimal('0.00'),
                rounding_policy='nearest'
            )
            
            created += 1
            print(f"✓ Создана кофейня: {shop.name}")
    
    print(f"Создано кофеен: {created}")

def create_staff():
    """Создание сотрудников"""
    print("\nСоздание сотрудников...")
    
    # Получаем пользователей-сотрудников
    manager_user = CustomUser.objects.get(username='manager1')
    barista_user = CustomUser.objects.get(username='barista1')
    cashier_user = CustomUser.objects.get(username='cashier1')
    
    # Получаем кофейни
    shop1 = CoffeeShop.objects.get(name='Кофейня на Тверской')
    shop2 = CoffeeShop.objects.get(name='Кофейня в центре')
    
    staff_data = [
        {
            'name': 'Алексей',
            'surname': 'Иванов',
            'patronymic': 'Петрович',
            'user': manager_user,
            'network_role': 'shop_manager',
            'coffee_shop': shop1,
            'personal_phone': '+79113333333',
            'email': 'manager1@coffee.ru',
            'hire_date': datetime.now().date() - timedelta(days=365),
            'employment_type': 'full_time',
            'salary': Decimal('80000.00'),
            'status': 'is_active'
        },
        {
            'name': 'Анна',
            'surname': 'Кузнецова',
            'patronymic': 'Сергеевна',
            'user': barista_user,
            'network_role': 'barista',
            'coffee_shop': shop1,
            'personal_phone': '+79114444444',
            'email': 'barista1@coffee.ru',
            'hire_date': datetime.now().date() - timedelta(days=180),
            'employment_type': 'full_time',
            'hourly_rate': Decimal('250.00'),
            'status': 'is_active'
        },
        {
            'name': 'Дмитрий',
            'surname': 'Смирнов',
            'patronymic': 'Александрович',
            'user': cashier_user,
            'network_role': 'cashier',
            'coffee_shop': shop2,
            'personal_phone': '+79115555555',
            'email': 'cashier1@coffee.ru',
            'hire_date': datetime.now().date() - timedelta(days=90),
            'employment_type': 'part_time',
            'hourly_rate': Decimal('200.00'),
            'status': 'is_active'
        },
    ]
    
    created = 0
    for staff_data_item in staff_data:
        if not Staff.objects.filter(
            name=staff_data_item['name'],
            surname=staff_data_item['surname'],
            patronymic=staff_data_item['patronymic']
        ).exists():
            staff = Staff.objects.create(**staff_data_item)
            created += 1
            print(f"✓ Создан сотрудник: {staff.surname} {staff.name}")
    
    print(f"Создано сотрудников: {created}")

def create_orders():
    """Создание заказов"""
    print("\nСоздание заказов...")
    
    # Получаем данные
    client1 = Client.objects.get(name='Иван Петров')
    client2 = Client.objects.get(name='Мария Сидорова')
    shop1 = CoffeeShop.objects.get(name='Кофейня на Тверской')
    shop2 = CoffeeShop.objects.get(name='Кофейня в центре')
    
    espresso = Recipe.objects.get(recipe_name='Эспрессо')
    cappuccino = Recipe.objects.get(recipe_name='Капучино')
    latte = Recipe.objects.get(recipe_name='Латте')
    americano = Recipe.objects.get(recipe_name='Американо')
    tea = Recipe.objects.get(recipe_name='Чай черный')
    croissant = Recipe.objects.get(recipe_name='Круассан')
    
    # Создаем несколько тестовых заказов
    orders_data = []
    
    # Заказ 1
    order1 = Order.objects.create(
        client=client1,
        client_name=client1.name,
        coffee_shop=shop1,
        order_type='in_store',
        status='completed',
        payment_status=True,
        payment_method='card',
        subtotal=Decimal('470.00'),
        tax_amount=Decimal('94.00'),
        discount_amount=Decimal('0.00'),
        source='pos'
    )
    orders_data.append(order1)
    
    # Позиции для заказа 1
    OrderItem.objects.create(
        order=order1,
        recipe=espresso,
        recipe_name=espresso.recipe_name,
        recipe_category=espresso.category,
        quantity=1,
        unit_price=espresso.price,
        item_subtotal=espresso.price * 1
    )
    
    OrderItem.objects.create(
        order=order1,
        recipe=croissant,
        recipe_name=croissant.recipe_name,
        recipe_category=croissant.category,
        quantity=2,
        unit_price=croissant.price,
        item_subtotal=croissant.price * 2
    )
    
    # Заказ 2
    order2 = Order.objects.create(
        client=client2,
        client_name=client2.name,
        coffee_shop=shop2,
        order_type='takeaway',
        status='completed',
        payment_status=True,
        payment_method='cash',
        subtotal=Decimal('660.00'),
        tax_amount=Decimal('132.00'),
        discount_amount=Decimal('50.00'),
        source='mobile_app'
    )
    orders_data.append(order2)
    
    # Позиции для заказа 2
    OrderItem.objects.create(
        order=order2,
        recipe=latte,
        recipe_name=latte.recipe_name,
        recipe_category=latte.category,
        quantity=2,
        unit_price=latte.price,
        item_subtotal=latte.price * 2
    )
    
    OrderItem.objects.create(
        order=order2,
        recipe=cappuccino,
        recipe_name=cappuccino.recipe_name,
        recipe_category=cappuccino.category,
        quantity=1,
        unit_price=cappuccino.price,
        item_subtotal=cappuccino.price * 1
    )
    
    # Обновляем итоговые суммы заказов
    for order in orders_data:
        order.save()
        print(f"✓ Создан заказ: #{order.order_number} на сумму {order.total_amount} руб.")
    
    print(f"Создано заказов: {len(orders_data)}")

def create_purchases():
    """Создание закупок"""
    print("\nСоздание закупок...")
    
    # Получаем данные
    supplier1 = Supplier.objects.get(name='Кофейные зерна ООО')
    supplier2 = Supplier.objects.get(name='Молочные продукты АО')
    
    arabica = Product.objects.get(product_code='COFFEE-0001')
    milk = Product.objects.get(product_code='MILK-0001')
    cups = Product.objects.get(product_code='CUP-0001')
    
    # Создаем закупку 1
    purchase1 = Purchase.objects.create(
        supplier=supplier1,
        supplier_name=supplier1.name,
        purchase_type='regular',
        status='received',
        subtotal=Decimal('30000.00'),
        tax_amount=Decimal('6000.00'),
        shipping_cost=Decimal('1000.00'),
        total_price=Decimal('37000.00'),
        payment_status='paid',
        expected_delivery_date=datetime.now().date() - timedelta(days=10),
        actual_delivery_date=datetime.now().date() - timedelta(days=8)
    )
    
    # Позиции для закупки 1
    PurchaseItem.objects.create(
        purchase=purchase1,
        product=arabica,
        product_name=arabica.name,
        product_unit=arabica.unit,
        ordered_quantity=Decimal('20.000'),
        received_quantity=Decimal('20.000'),
        unit='кг',
        unit_price=Decimal('1500.00'),
        item_subtotal=Decimal('30000.00'),
        receiving_status='received',
        quality_check='passed'
    )
    
    # Создаем закупку 2
    purchase2 = Purchase.objects.create(
        supplier=supplier2,
        supplier_name=supplier2.name,
        purchase_type='regular',
        status='received',
        subtotal=Decimal('16000.00'),
        tax_amount=Decimal('3200.00'),
        shipping_cost=Decimal('500.00'),
        total_price=Decimal('19700.00'),
        payment_status='paid',
        expected_delivery_date=datetime.now().date() - timedelta(days=5),
        actual_delivery_date=datetime.now().date() - timedelta(days=4)
    )
    
    # Позиции для закупки 2
    PurchaseItem.objects.create(
        purchase=purchase2,
        product=milk,
        product_name=milk.name,
        product_unit=milk.unit,
        ordered_quantity=Decimal('200.000'),
        received_quantity=Decimal('200.000'),
        unit='л',
        unit_price=Decimal('80.00'),
        item_subtotal=Decimal('16000.00'),
        receiving_status='received',
        quality_check='passed'
    )
    
    print(f"✓ Создана закупка: #{purchase1.purchase_number} от {purchase1.supplier.name}")
    print(f"✓ Создана закупка: #{purchase2.purchase_number} от {purchase2.supplier.name}")
    print(f"Создано закупок: 2")

def create_organization():
    """Создание организации"""
    print("\nСоздание организации...")
    
    if not Organization.objects.exists():
        org = Organization.objects.create(
            name='Кофейная сеть "CoffeeChain"',
            legal_name='ООО "Кофейная сеть"',
            address='Москва, ул. Тверская, 10',
            phone='+74950000000',
            email='info@coffeechain.ru',
            tax_id='7700123456',
            default_currency='RUB',
            default_timezone='Europe/Moscow'
        )
        
        # Создаем настройки сети
        NetworkSettings.objects.create(
            organization=org,
            order_prefix='ORD',
            invoice_prefix='INV',
            receipt_prefix='RCP',
            shop_open_time='08:00',
            shop_close_time='22:00',
            default_tax_rate=Decimal('20.00'),
            service_charge_rate=Decimal('0.00'),
            low_stock_threshold=Decimal('20.00')
        )
        
        print(f"✓ Создана организация: {org.name}")
    else:
        print("✓ Организация уже существует")

def create_supplier_products():
    """Создание связи поставщиков с продуктами"""
    print("\nСоздание связи поставщиков с продуктами...")
    
    # Получаем поставщиков и продукты
    coffee_supplier = Supplier.objects.get(name='Кофейные зерна ООО')
    milk_supplier = Supplier.objects.get(name='Молочные продукты АО')
    sugar_supplier = Supplier.objects.get(name='Сахар и сиропы ИП')
    
    arabica = Product.objects.get(product_code='COFFEE-0001')
    robusta = Product.objects.get(product_code='COFFEE-0002')
    milk = Product.objects.get(product_code='MILK-0001')
    cream = Product.objects.get(product_code='MILK-0002')
    vanilla = Product.objects.get(product_code='SYRUP-0001')
    caramel = Product.objects.get(product_code='SYRUP-0002')
    
    # Создаем связи
    SupplierProduct.objects.get_or_create(
        supplier=coffee_supplier,
        product=arabica,
        defaults={'unit_price': Decimal('1500.00'), 'min_order_quantity': Decimal('5.000')}
    )
    
    SupplierProduct.objects.get_or_create(
        supplier=coffee_supplier,
        product=robusta,
        defaults={'unit_price': Decimal('1200.00'), 'min_order_quantity': Decimal('5.000')}
    )
    
    SupplierProduct.objects.get_or_create(
        supplier=milk_supplier,
        product=milk,
        defaults={'unit_price': Decimal('80.00'), 'min_order_quantity': Decimal('50.000')}
    )
    
    SupplierProduct.objects.get_or_create(
        supplier=milk_supplier,
        product=cream,
        defaults={'unit_price': Decimal('120.00'), 'min_order_quantity': Decimal('10.000')}
    )
    
    SupplierProduct.objects.get_or_create(
        supplier=sugar_supplier,
        product=vanilla,
        defaults={'unit_price': Decimal('300.00'), 'min_order_quantity': Decimal('5.000')}
    )
    
    SupplierProduct.objects.get_or_create(
        supplier=sugar_supplier,
        product=caramel,
        defaults={'unit_price': Decimal('320.00'), 'min_order_quantity': Decimal('5.000')}
    )
    
    print("✓ Связи поставщиков с продуктами созданы")

def create_staff_schedules():
    """Создание графиков работы сотрудников"""
    print("\nСоздание графиков работы...")
    
    # Получаем сотрудников
    manager = Staff.objects.get(surname='Иванов')
    barista = Staff.objects.get(surname='Кузнецова')
    
    # Создаем график на текущую неделю
    week_start = datetime.now().date() - timedelta(days=datetime.now().weekday())
    
    schedule_data = {
        "monday": {"shift": "day", "hours": 8, "start": "08:00", "end": "16:00"},
        "tuesday": {"shift": "day", "hours": 8, "start": "08:00", "end": "16:00"},
        "wednesday": {"shift": "day", "hours": 8, "start": "08:00", "end": "16:00"},
        "thursday": {"shift": "day", "hours": 8, "start": "08:00", "end": "16:00"},
        "friday": {"shift": "day", "hours": 8, "start": "08:00", "end": "16:00"},
        "saturday": {"shift": None, "hours": 0, "start": None, "end": None},
        "sunday": {"shift": None, "hours": 0, "start": None, "end": None},
    }
    
    StaffSchedule.objects.get_or_create(
        staff=manager,
        week_start=week_start,
        defaults={'schedule': schedule_data}
    )
    
    print("✓ График работы создан")

def main():
    """Основная функция"""
    print("=" * 60)
    print("Начало заполнения базы данных тестовыми данными")
    print("=" * 60)
    
    try:
        # Создаем данные в правильном порядке (с учетом зависимостей)
        create_superuser()
        create_cities()
        create_regions()
        create_users()
        create_clients()
        create_suppliers()
        create_product_categories()
        create_products()
        create_recipes()
        create_coffee_shops()
        create_staff()
        create_orders()
        create_purchases()
        create_organization()
        create_supplier_products()
        create_staff_schedules()
        
        print("\n" + "=" * 60)
        print("Заполнение базы данных завершено успешно!")
        print("=" * 60)
        
        # Выводим сводную информацию
        print("\nСводная информация:")
        print(f"- Города: {City.objects.count()}")
        print(f"- Районы: {Region.objects.count()}")
        print(f"- Пользователи: {CustomUser.objects.count()}")
        print(f"- Клиенты: {Client.objects.count()}")
        print(f"- Поставщики: {Supplier.objects.count()}")
        print(f"- Продукты: {Product.objects.count()}")
        print(f"- Рецепты: {Recipe.objects.count()}")
        print(f"- Кофейни: {CoffeeShop.objects.count()}")
        print(f"- Сотрудники: {Staff.objects.count()}")
        print(f"- Заказы: {Order.objects.count()}")
        print(f"- Закупки: {Purchase.objects.count()}")
        
        print("\nДанные для входа:")
        print("Суперадмин: admin / admin123")
        print("Клиент 1: client1 / password123")
        print("Менеджер: manager1 / password123")
        
    except Exception as e:
        print(f"\n❌ Ошибка при заполнении данных: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == '__main__':
    main()