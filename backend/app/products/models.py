# backend/app/products/models.py
from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal
import uuid

class ProductCategory(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    category_code = models.CharField(max_length=20, unique=True, db_index=True)
    name = models.CharField(max_length=100)
    parent_category = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True, related_name='subcategories')
    description = models.TextField(blank=True)
    
    # Классификация
    product_type = models.CharField(max_length=50, choices=[
        ('raw_material', 'Сырье'),
        ('packaging', 'Упаковка'),
        ('consumables', 'Расходные материалы'),
    ], default='raw_material')
    
    # Учет
    unit_of_measure = models.CharField(max_length=50, default='шт')
    is_perishable = models.BooleanField(default=False)
    shelf_life_days = models.IntegerField(null=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'product_categories'
        verbose_name = 'Категория продукта'
        verbose_name_plural = 'Категории продуктов'
        ordering = ['name']
    
    def __str__(self):
        return self.name

class Product(models.Model):
    class ProductStatus(models.TextChoices):
        ACTIVE = 'active', 'Активен'
        NEAR_OF_STOCK = 'near_of_stock', 'Скоро закончится'
        OUT_OF_STOCK = 'out_of_stock', 'Нет в наличии'
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    product_code = models.CharField(max_length=50, unique=True, db_index=True)  # PROD-001
    
    # Основная информация
    name = models.CharField(max_length=255)
    category = models.ForeignKey(ProductCategory, on_delete=models.PROTECT, related_name='products')
    
    # Описание
    description = models.TextField(blank=True)
    specifications = models.JSONField(default=dict, blank=True)  # Технические характеристики
    barcode = models.CharField(max_length=50, blank=True, unique=True)
    sku = models.CharField(max_length=50, blank=True)  # SKU поставщика
    
    # Количество
    amount = models.DecimalField(
        max_digits=12,
        decimal_places=3,
        default=0,
        validators=[MinValueValidator(Decimal('0.000'))],
        help_text="Общее количество в центральном складе"
    )
    unit = models.CharField(max_length=50, default='шт')
    
    # Стоимость
    purchase_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=Decimal('0.00'),
        validators=[MinValueValidator(Decimal('0.00'))]
    )
    average_cost = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=Decimal('0.00'),
        validators=[MinValueValidator(Decimal('0.00'))]
    )
    last_purchase_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=Decimal('0.00'),
        validators=[MinValueValidator(Decimal('0.00'))]
    )
    
    # Управление запасами
    min_stock_level = models.DecimalField(max_digits=10, decimal_places=3, default=Decimal('10.000'))
    reorder_point = models.DecimalField(max_digits=10, decimal_places=3, default=Decimal('20.000'))
    max_stock_level = models.DecimalField(max_digits=10, decimal_places=3, null=True, blank=True)
    lead_time_days = models.IntegerField(default=7)  # Время поставки
    
    # Срок годности
    is_perishable = models.BooleanField(default=False)
    shelf_life_days = models.IntegerField(null=True, blank=True)
    requires_refrigeration = models.BooleanField(default=False)
    
    # Статус
    status = models.CharField(max_length=20, choices=ProductStatus.choices, default=ProductStatus.ACTIVE)
    is_active = models.BooleanField(default=True)
    
    # Поставщики
    preferred_supplier_id = models.UUIDField(null=True, blank=True)
    alternative_supplier_ids = models.JSONField(default=list, blank=True)
    
    # Размеры и вес
    weight = models.DecimalField(max_digits=8, decimal_places=3, null=True, blank=True)
    volume = models.DecimalField(max_digits=8, decimal_places=3, null=True, blank=True)
    dimensions = models.JSONField(default=dict, blank=True)  # {length: 10, width: 5, height: 3}
    
    # Хранение
    storage_conditions = models.JSONField(default=dict, blank=True)  # {temperature: "2-8°C", humidity: "<60%"}
    storage_location = models.CharField(max_length=100, blank=True)  # "Склад A, Стеллаж 3"
    
    # Использование в рецептах
    used_in_recipes = models.JSONField(default=list, blank=True)  # recipe_ids
    monthly_consumption = models.DecimalField(max_digits=10, decimal_places=3, default=0)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'products'
        verbose_name = 'Продукт'
        verbose_name_plural = 'Продукты'
        ordering = ['category__name', 'name']
        indexes = [
            models.Index(fields=['category', 'status']),
            models.Index(fields=['barcode']),
            models.Index(fields=['sku']),
        ]
    
    def __str__(self):
        return f"{self.name} ({self.product_code})"

    def update_status_by_stock(self):
        """
        Обновляет статус продукта в зависимости от остатка
        """
        if self.amount <= 0 or self.amount <= self.min_stock_level:
            new_status = Product.ProductStatus.OUT_OF_STOCK
        elif self.amount <= self.reorder_point:
            new_status = Product.ProductStatus.NEAR_OF_STOCK
        else:
            new_status = Product.ProductStatus.ACTIVE

        if self.status != new_status:
            self.status = new_status
            self.save(update_fields=['status'])
    
    def save(self, *args, **kwargs):
        # Автогенерация product_code
        if not self.product_code:
            category_prefix = "PROD"
            if self.category and hasattr(self.category, 'category_code'):
                category_prefix = self.category.category_code[:4].upper()
            
            last_product = Product.objects.filter(category=self.category).last()
            next_num = 1
            if last_product and last_product.product_code:
                try:
                    last_num = int(last_product.product_code.split('-')[-1])
                    next_num = last_num + 1
                except:
                    pass
            
            self.product_code = f"{category_prefix}-{next_num:04d}"
        
        super().save(*args, **kwargs)

class ProductPriceHistory(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='price_history')
    
    purchase_price = models.DecimalField(max_digits=10, decimal_places=2)
    effective_date = models.DateField()
    supplier_id = models.UUIDField(null=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'product_price_history'
        ordering = ['-effective_date']
    
    def __str__(self):
        return f"{self.product.name}: {self.purchase_price} on {self.effective_date}"