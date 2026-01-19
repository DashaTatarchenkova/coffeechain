# backend/app/warehouse/models.py
from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal
from django.utils import timezone 
import uuid

class Warehouse(models.Model):
    class WarehouseType(models.TextChoices):
        CENTRAL = 'central', 'Центральный склад'
        REGIONAL = 'regional', 'Региональный склад'
        SHOP = 'shop', 'Склад кофейни'
        COLD = 'cold', 'Холодильный склад'
        DRY = 'dry', 'Сухой склад'
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    warehouse_code = models.CharField(max_length=20, unique=True, db_index=True)  # WH-MOS-001
    
    # Локация
    name = models.CharField(max_length=200)
    warehouse_type = models.CharField(max_length=20, choices=WarehouseType.choices, default=WarehouseType.REGIONAL)
    
    region = models.ForeignKey('regions.Region', on_delete=models.CASCADE, related_name='warehouses', null=True, blank=True)
    
    # Привязка к кофейне (если склад кофейни)
    coffee_shop = models.ForeignKey('coffeeshops.CoffeeShop', on_delete=models.CASCADE, 
                                   null=True, blank=True, related_name='warehouses')
    
    # Адрес и контакты
    address = models.TextField()
    contact_person = models.CharField(max_length=255, blank=True)
    contact_phone = models.CharField(max_length=20, blank=True)
    
    # Характеристики
    total_area = models.DecimalField(max_digits=8, decimal_places=2, default=0)  # кв.м.
    capacity = models.DecimalField(max_digits=12, decimal_places=3, default=0)  # Общая вместимость
    
    # Температурные режимы
    temperature_min = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    temperature_max = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    humidity_min = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    humidity_max = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    
    # Управление
    manager_id = models.UUIDField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'warehouses'
        verbose_name = 'Склад'
        verbose_name_plural = 'Склады'
        ordering = ['warehouse_type', 'name']
    
    def __str__(self):
        return f"{self.name} ({self.get_warehouse_type_display()})"

class Stock(models.Model):
    class StockStatus(models.TextChoices):
        IN_STOCK = 'in_stock', 'В наличии'
        LOW_STOCK = 'low_stock', 'Мало'
        OUT_OF_STOCK = 'out_of_stock', 'Нет в наличии'
        RESERVED = 'reserved', 'Зарезервировано'
        EXPIRED = 'expired', 'Просрочено'
        DAMAGED = 'damaged', 'Повреждено'
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    stock_id = models.CharField(max_length=50, unique=True, db_index=True)  # STK-001-001
    
    # Продукт
    product = models.ForeignKey('products.Product', on_delete=models.CASCADE, related_name='stock_items')
    product_name = models.CharField(max_length=255)  # Кэшированное имя
    product_unit = models.CharField(max_length=50)
    
    # Склад
    warehouse = models.ForeignKey(Warehouse, on_delete=models.CASCADE, related_name='stock_items')
    location_code = models.CharField(max_length=50, blank=True)  # A-01-02 (ряд-стеллаж-полка)
    
    # Количество
    quantity_available = models.DecimalField(
        max_digits=12,
        decimal_places=3,
        default=Decimal('0.000'),
        validators=[MinValueValidator(Decimal('0.000'))]
    )
    quantity_reserved = models.DecimalField(
        max_digits=12,
        decimal_places=3,
        default=Decimal('0.000')
    )
    quantity_on_hand = models.DecimalField(
        max_digits=12,
        decimal_places=3,
        default=Decimal('0.000'),
        help_text="Фактическое количество после инвентаризации"
    )
    
    # Статус
    status = models.CharField(max_length=20, choices=StockStatus.choices, default=StockStatus.IN_STOCK)
    is_active = models.BooleanField(default=True)
    
    # Уровни запасов
    min_level = models.DecimalField(max_digits=10, decimal_places=3, default=Decimal('10.000'))
    reorder_level = models.DecimalField(max_digits=10, decimal_places=3, default=Decimal('20.000'))
    max_level = models.DecimalField(max_digits=10, decimal_places=3, null=True, blank=True)
    
    # Партия и срок годности
    batch_number = models.CharField(max_length=100, blank=True)
    expiry_date = models.DateField(null=True, blank=True)
    manufactured_date = models.DateField(null=True, blank=True)
    
    # Стоимость
    unit_cost = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0.00'))
    total_value = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal('0.00'))
    
    # Перемещения
    last_received_date = models.DateTimeField(null=True, blank=True)
    last_issued_date = models.DateTimeField(null=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    last_counted = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        db_table = 'stocks'
        verbose_name = 'Запас'
        verbose_name_plural = 'Запасы'
        unique_together = ['product', 'warehouse', 'batch_number']
        indexes = [
            models.Index(fields=['product', 'status']),
            models.Index(fields=['warehouse', 'expiry_date']),
            models.Index(fields=['status', 'expiry_date']),
        ]
    
    def __str__(self):
        return f"{self.product_name}: {self.quantity_available} {self.product_unit} at {self.warehouse.name}"
    
    def save(self, *args, **kwargs):
        # Автогенерация stock_id
        if not self.stock_id:
            product_prefix = "STK"
            if self.product and hasattr(self.product, 'product_code'):
                product_prefix = self.product.product_code[:3]
            
            last_stock = Stock.objects.filter(product=self.product).last()
            next_num = 1
            if last_stock and last_stock.stock_id:
                try:
                    last_num = int(last_stock.stock_id.split('-')[-1])
                    next_num = last_num + 1
                except:
                    pass
            
            self.stock_id = f"{product_prefix}-{self.warehouse.warehouse_code}-{next_num:03d}"
        
        # Расчет общей стоимости
        self.total_value = self.unit_cost * self.quantity_available
        
        # Определение статуса
        if self.quantity_available <= 0:
            self.status = Stock.StockStatus.OUT_OF_STOCK
        elif self.quantity_available <= self.min_level:
            self.status = Stock.StockStatus.LOW_STOCK
        elif self.expiry_date and self.expiry_date < timezone.now().date():
            self.status = Stock.StockStatus.EXPIRED
        
        super().save(*args, **kwargs)

class StockMovement(models.Model):
    class MovementType(models.TextChoices):
        RECEIPT = 'receipt', 'Поступление'
        ISSUE = 'issue', 'Выдача'
        TRANSFER = 'transfer', 'Перемещение'
        ADJUSTMENT = 'adjustment', 'Корректировка'
        RETURN = 'return', 'Возврат'
        WRITE_OFF = 'write_off', 'Списание'
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    movement_number = models.CharField(max_length=50, unique=True, db_index=True)  # MOV-20240115-001
    
    # Тип движения
    movement_type = models.CharField(max_length=20, choices=MovementType.choices)
    reference_type = models.CharField(max_length=50, blank=True)  # purchase, order, transfer
    reference_id = models.UUIDField(null=True, blank=True)  # ID закупки, заказа и т.д.
    reference_number = models.CharField(max_length=100, blank=True)  # Номер документа
    
    # Продукт и склады
    product = models.ForeignKey('products.Product', on_delete=models.PROTECT, related_name='movements')
    
    from_warehouse = models.ForeignKey(Warehouse, on_delete=models.PROTECT, 
                                       related_name='outgoing_movements', null=True, blank=True)
    
    to_warehouse = models.ForeignKey(Warehouse, on_delete=models.PROTECT, 
                                     related_name='incoming_movements', null=True, blank=True)
    
    # Кофейня (для выдачи)
    coffee_shop_id = models.UUIDField(null=True, blank=True)
    
    # Количество
    quantity = models.DecimalField(
        max_digits=12,
        decimal_places=3,
        validators=[MinValueValidator(Decimal('0.001'))]
    )
    unit = models.CharField(max_length=50)
    
    # Стоимость
    unit_cost = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0.00'))
    total_value = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal('0.00'))
    
    # Партия
    batch_number = models.CharField(max_length=100, blank=True)
    expiry_date = models.DateField(null=True, blank=True)
    
    # Ответственные
    performed_by = models.UUIDField(null=True, blank=True)  # Кто выполнил
    authorized_by = models.UUIDField(null=True, blank=True)  # Кто утвердил
    
    # Примечания
    notes = models.TextField(blank=True)
    reason = models.CharField(max_length=255, blank=True)  # Причина корректировки/списания
    
    movement_date = models.DateTimeField(auto_now_add=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'stock_movements'
        verbose_name = 'Движение запасов'
        verbose_name_plural = 'Движения запасов'
        ordering = ['-movement_date']
        indexes = [
            models.Index(fields=['movement_type', 'movement_date']),
            models.Index(fields=['product', 'movement_date']),
            models.Index(fields=['reference_id', 'reference_type']),
        ]
    
    def __str__(self):
        return f"{self.get_movement_type_display()} #{self.movement_number}"