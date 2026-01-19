# backend/app/suppliers/models.py
from django.db import models
import uuid

class Supplier(models.Model):
    class SupplierType(models.TextChoices):
        WHOLESALER = 'wholesaler', 'Оптовик'
        MANUFACTURER = 'manufacturer', 'Производитель'
        DISTRIBUTOR = 'distributor', 'Дистрибьютор'
        LOCAL = 'local', 'Местный поставщик'
        IMPORT = 'import', 'Импортер'
    
    class SupplierStatus(models.TextChoices):
        ACTIVE = 'active', 'Активен'
        INACTIVE = 'inactive', 'Неактивен'
        SUSPENDED = 'suspended', 'Приостановлен'
        BLACKLISTED = 'blacklisted', 'В черном списке'
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    supplier_code = models.CharField(max_length=20, unique=True, db_index=True)  # SUP-001
    
    # Основная информация
    name = models.CharField(max_length=255)
    supplier_type = models.CharField(max_length=20, choices=SupplierType.choices, default=SupplierType.WHOLESALER)
    status = models.CharField(max_length=20, choices=SupplierStatus.choices, default=SupplierStatus.ACTIVE)
    
    # Контактная информация
    contact_person = models.CharField(max_length=255, blank=True)
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    website = models.URLField(blank=True)
    
    # Адрес
    address = models.TextField()
    postal_code = models.CharField(max_length=20, blank=True)
    country = models.CharField(max_length=100, default='Россия')
    
    # Реквизиты
    tax_id = models.CharField(max_length=50, blank=True)  # ИНН
    legal_name = models.CharField(max_length=255, blank=True)  # Юридическое название
    bank_details = models.JSONField(default=dict, blank=True)  # Банковские реквизиты
    
    # Специализация
    product_categories = models.JSONField(default=list, blank=True)  # Категории продуктов
    specialties = models.TextField(blank=True)  # Специализация
    
    # Условия работы
    payment_terms = models.CharField(max_length=100, blank=True)  # "30 дней после поставки"
    minimum_order_value = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    delivery_time_days = models.IntegerField(default=7)
    return_policy = models.TextField(blank=True)
    
    # Статистика
    total_orders = models.PositiveIntegerField(default=0)
    total_spent = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    last_order_date = models.DateField(null=True, blank=True)
    
    # Контактные лица
    sales_contact = models.JSONField(default=dict, blank=True)
    support_contact = models.JSONField(default=dict, blank=True)
    
    # Документы
    contract_number = models.CharField(max_length=100, blank=True)
    contract_start = models.DateField(null=True, blank=True)
    contract_end = models.DateField(null=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'suppliers'
        verbose_name = 'Поставщик'
        verbose_name_plural = 'Поставщики'
        ordering = ['name']
        indexes = [
            models.Index(fields=['supplier_type', 'status']),
        ]
    
    def __str__(self):
        return f"{self.name} ({self.supplier_code})"
    
    def save(self, *args, **kwargs):
        # Автогенерация supplier_code
        if not self.supplier_code:
            last_supplier = Supplier.objects.last()
            next_num = 1
            if last_supplier and last_supplier.supplier_code:
                try:
                    last_num = int(last_supplier.supplier_code.split('-')[-1])
                    next_num = last_num + 1
                except:
                    pass
            
            self.supplier_code = f"SUP-{next_num:03d}"
        
        super().save(*args, **kwargs)

class SupplierProduct(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE, related_name='supplied_products')
    
    product = models.ForeignKey('products.Product', on_delete=models.CASCADE, related_name='suppliers')
    
    # Условия поставки конкретного продукта
    supplier_product_code = models.CharField(max_length=100, blank=True)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    min_order_quantity = models.DecimalField(max_digits=10, decimal_places=3, default=1)
    available_quantity = models.DecimalField(max_digits=10, decimal_places=3, null=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'supplier_products'
        unique_together = ['supplier', 'product']
    
    def __str__(self):
        return f"{self.supplier.name} → {self.product.name}"