# backend/app/purchases/models.py
from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal
import uuid

class Purchase(models.Model):
    class PurchaseStatus(models.TextChoices):
        DRAFT = 'draft', 'Черновик'
        REQUESTED = 'requested', 'Запрошено'
        APPROVED = 'approved', 'Утверждено'
        ORDERED = 'ordered', 'Заказано'
        PARTIALLY_RECEIVED = 'partially_received', 'Частично получено'
        RECEIVED = 'received', 'Получено'
        CANCELLED = 'cancelled', 'Отменено'
        PAID = 'paid', 'Оплачено'
    
    class PurchaseType(models.TextChoices):
        REGULAR = 'regular', 'Регулярная'
        URGENT = 'urgent', 'Срочная'
        BULK = 'bulk', 'Оптовая'
        SEASONAL = 'seasonal', 'Сезонная'
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    purchase_number = models.CharField(max_length=50, unique=True, db_index=True)  # PUR-20240115-001
    
    # Поставщик
    supplier = models.ForeignKey('suppliers.Supplier', on_delete=models.PROTECT, related_name='purchases')
    supplier_name = models.CharField(max_length=255)  # Кэшированное имя
    
    # Локация
    destination_shop_id = models.UUIDField(null=True, blank=True)  # Кофейня получатель (null = центральный склад)
    destination_warehouse_id = models.UUIDField(null=True, blank=True)
    
    # Информация о закупке
    purchase_type = models.CharField(max_length=20, choices=PurchaseType.choices, default=PurchaseType.REGULAR)
    status = models.CharField(max_length=30, choices=PurchaseStatus.choices, default=PurchaseStatus.DRAFT)
    priority = models.CharField(max_length=20, default='normal', choices=[
        ('low', 'Низкий'),
        ('normal', 'Нормальный'),
        ('high', 'Высокий'),
        ('urgent', 'Срочный'),
    ])
    
    # Временные метки
    order_date = models.DateTimeField(null=True, blank=True)
    expected_delivery_date = models.DateField(null=True, blank=True)
    actual_delivery_date = models.DateField(null=True, blank=True)
    
    # Стоимость
    subtotal = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=Decimal('0.00'),
        validators=[MinValueValidator(Decimal('0.00'))]
    )
    tax_amount = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0.00'))
    shipping_cost = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0.00'))
    discount_amount = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0.00'))
    total_price = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=Decimal('0.00'),
        validators=[MinValueValidator(Decimal('0.00'))]
    )
    
    # Оплата
    payment_terms = models.CharField(max_length=100, blank=True)  # "30 дней"
    payment_due_date = models.DateField(null=True, blank=True)
    payment_status = models.CharField(max_length=20, default='unpaid', choices=[
        ('unpaid', 'Не оплачено'),
        ('partially_paid', 'Частично оплачено'),
        ('paid', 'Оплачено'),
    ])
    paid_amount = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal('0.00'))
    
    # Документация
    invoice_number = models.CharField(max_length=100, blank=True)
    delivery_note = models.CharField(max_length=100, blank=True)
    
    # Ответственные
    requested_by = models.UUIDField(null=True, blank=True)  # Кто запросил
    approved_by = models.UUIDField(null=True, blank=True)  # Кто утвердил
    received_by = models.UUIDField(null=True, blank=True)  # Кто принял
    
    # Примечания
    notes = models.TextField(blank=True)
    rejection_reason = models.TextField(blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'purchases'
        verbose_name = 'Закупка'
        verbose_name_plural = 'Закупки'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['supplier', 'status']),
            models.Index(fields=['purchase_number']),
        ]
    
    @property
    def region_id(self):
        """Получить region_id через поставщика или назначение"""
        # Здесь нужно реализовать логику получения region_id
        return None
    
    @property
    def city_id(self):
        """Получить city_id"""
        # Здесь нужно реализовать логику получения city_id
        return None

    def __str__(self):
        return f"Purchase #{self.purchase_number}"
    
    def save(self, *args, **kwargs):
        # Автогенерация purchase_number
        if not self.purchase_number:
            from django.utils import timezone
            date_str = timezone.now().strftime('%Y%m%d')
            
            prefix = "PUR"
            if self.purchase_type:
                prefix = self.purchase_type[:3].upper()
            
            today_start = timezone.now().replace(hour=0, minute=0, second=0, microsecond=0)
            today_purchases = Purchase.objects.filter(created_at__gte=today_start).count()
            
            next_num = today_purchases + 1
            
            self.purchase_number = f"{prefix}-{date_str}-{next_num:03d}"
        
        # Расчет итоговой суммы
        self.total_price = self.subtotal + self.tax_amount + self.shipping_cost - self.discount_amount
        
        super().save(*args, **kwargs)

class PurchaseItem(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    purchase = models.ForeignKey(Purchase, on_delete=models.CASCADE, related_name='items')
    
    # Продукт
    product = models.ForeignKey('products.Product', on_delete=models.PROTECT, related_name='purchase_items')
    product_name = models.CharField(max_length=255)
    product_unit = models.CharField(max_length=50)
    
    # Количество
    ordered_quantity = models.DecimalField(
        max_digits=10,
        decimal_places=3,
        validators=[MinValueValidator(Decimal('0.001'))]
    )
    received_quantity = models.DecimalField(
        max_digits=10,
        decimal_places=3,
        default=Decimal('0.000')
    )
    unit = models.CharField(max_length=50)
    
    # Цена
    unit_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.00'))]
    )
    discount_percentage = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    
    # Стоимость
    item_subtotal = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal('0.00'))
    item_tax = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0.00'))
    item_total = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal('0.00'))
    
    # Статус получения
    receiving_status = models.CharField(max_length=20, default='pending', choices=[
        ('pending', 'Ожидает'),
        ('partially_received', 'Частично получено'),
        ('received', 'Получено'),
        ('rejected', 'Отклонено'),
    ])
    
    # Качество
    quality_check = models.CharField(max_length=20, default='pending', choices=[
        ('pending', 'Ожидает проверки'),
        ('passed', 'Пройдено'),
        ('failed', 'Не пройдено'),
        ('partial', 'Частично пройдено'),
    ])
    quality_notes = models.TextField(blank=True)
    
    # Срок годности
    batch_number = models.CharField(max_length=100, blank=True)
    expiry_date = models.DateField(null=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'purchase_items'
        verbose_name = 'Позиция закупки'
        verbose_name_plural = 'Позиции закупок'
    
    def __str__(self):
        return f"{self.product_name} x{self.ordered_quantity} (Purchase #{self.purchase.purchase_number})"
    
    def save(self, *args, **kwargs):
        # Расчет стоимости
        discount_amount = float(self.unit_price * self.ordered_quantity) * (self.discount_percentage / 100)
        self.item_subtotal = float(self.unit_price * self.ordered_quantity) - discount_amount
        self.item_total = self.item_subtotal + float(self.item_tax)
        
        super().save(*args, **kwargs)
        
        # Обновление суммы закупки
        if self.purchase:
            self.purchase.subtotal = sum(item.item_subtotal for item in self.purchase.items.all())
            self.purchase.tax_amount = sum(item.item_tax for item in self.purchase.items.all())
            self.purchase.save()