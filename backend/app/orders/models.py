# backend/app/orders/models.py
from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal
from django.utils import timezone
import uuid
from django.db import transaction
from django.db.models import F

class Order(models.Model):
    class Status(models.TextChoices):
        PENDING = 'pending', 'Ожидает подтверждения'
        CONFIRMED = 'confirmed', 'Подтвержден'
        PREPARING = 'preparing', 'Готовится'
        READY = 'ready', 'Готов к выдаче'
        COMPLETED = 'completed', 'Выполнен'
        CANCELLED = 'cancelled', 'Отменен'
    
    class OrderType(models.TextChoices):
        IN_STORE = 'in_store', 'В кофейне'
        TAKEAWAY = 'takeaway', 'С собой'
        ONLINE = 'online', 'Онлайн-заказ'
    
    class PaymentMethod(models.TextChoices):
        CASH = 'cash', 'При получении'
        CARD = 'card', 'Карта'
        ONLINE = 'sbp', 'СБП'
    
    STATUS_TIMESTAMP_MAP = {
        Status.CONFIRMED: 'confirmed_at',
        Status.PREPARING: 'preparing_at',
        Status.READY: 'ready_at',
        Status.COMPLETED: 'completed_at',
        Status.CANCELLED: 'cancelled_at',
    }
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    order_number = models.CharField(max_length=30, unique=True, db_index=True)  # ORD-MOS-001-20240115-0001
    
    # Клиент
    client = models.ForeignKey('clients.Client', on_delete=models.SET_NULL, null=True, related_name='orders')
    client_name = models.CharField(max_length=255, blank=True)  # Кэшированное имя
    
    # Локация
    coffee_shop = models.ForeignKey('coffeeshops.CoffeeShop', on_delete=models.PROTECT, related_name='orders')
    
    # Информация о заказе
    order_type = models.CharField(max_length=20, choices=OrderType.choices, default=OrderType.IN_STORE)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    
    # Временные метки
    order_date = models.DateTimeField(auto_now_add=True)
    confirmed_at = models.DateTimeField(null=True, blank=True)
    preparing_at = models.DateTimeField(null=True, blank=True)
    ready_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    cancelled_at = models.DateTimeField(null=True, blank=True)
    
    # Оплата
    payment_status = models.BooleanField(default=False)  # Оплачен ли заказ
    payment_method = models.CharField(max_length=20, choices=PaymentMethod.choices, null=True, blank=True)
    payment_reference = models.CharField(max_length=100, blank=True)  # ID транзакции
    paid_at = models.DateTimeField(null=True, blank=True)
    
    # Стоимость
    subtotal = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=Decimal('0.00'),
        validators=[MinValueValidator(Decimal('0.00'))]
    )
    tax_amount = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0.00'))
    service_charge = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0.00'))
    discount_amount = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0.00'))
    
    total_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=Decimal('0.00'),
        validators=[MinValueValidator(Decimal('0.00'))]
    )
    
    # Персонал
    cashier_id = models.UUIDField(null=True, blank=True)
    barista_id = models.UUIDField(null=True, blank=True)
    
    # Технические поля
    source = models.CharField(max_length=50, default='pos', choices=[
        ('pos', 'POS-система'),
        ('mobile_app', 'Мобильное приложение'),
        ('website', 'Веб-сайт')
    ])
    is_accounted = models.BooleanField(default=False)
    is_accounted_for_client = models.BooleanField(default=False)
    is_stock_deducted = models.BooleanField(default=False)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'orders'
        verbose_name = 'Заказ'
        verbose_name_plural = 'Заказы'
        ordering = ['-order_date']
        indexes = [
            models.Index(fields=['coffee_shop', 'status']),
            models.Index(fields=['client', 'order_date']),
            models.Index(fields=['order_number']),
        ]
    
    @property
    def region_id(self):
        """Получить region_id через кофейню"""
        return self.coffee_shop.region_id if self.coffee_shop else None
    
    @property
    def city_id(self):
        """Получить city_id через кофейню и регион"""
        if self.coffee_shop and self.coffee_shop.region:
            return self.coffee_shop.region.city_id
        return None

    def __str__(self):
        return f"Order #{self.order_number}"
    
    def _update_coffee_shop_stats(self):
        from coffeeshops.models import CoffeeShop

        with transaction.atomic():
            CoffeeShop.objects.filter(id=self.coffee_shop_id).update(
                total_orders=F('total_orders') + 1,
                total_revenue=F('total_revenue') + self.total_amount
            )

    def save(self, *args, **kwargs):
        is_new = self._state.adding
        previous_status = None
        if self.client:
            self.client_name = self.client.name

        if not is_new:
            previous_status = Order.objects.filter(pk=self.pk)\
                .values_list('status', flat=True)\
                .first()

        # Автогенерация order_number
        if not self.order_number:
            date_str = timezone.now().strftime('%Y%m%d')
            
            shop_code = "SHOP"
            if self.coffee_shop:
                shop_code = self.coffee_shop.shop_code[:7]
            
            today_start = timezone.now().replace(hour=0, minute=0, second=0, microsecond=0)
            today_orders = Order.objects.filter(
                coffee_shop=self.coffee_shop,
                order_date__gte=today_start
            ).count()
            
            next_num = today_orders + 1
            self.order_number = f"ORD-{shop_code}-{date_str}-{next_num:04d}"
        
        # Расчет итоговой суммы (без отсутствующих полей)
        self.total_amount = (
            self.subtotal +
            self.tax_amount +
            self.service_charge -
            self.discount_amount
        )

        # === АВТОМАТИЧЕСКИЕ TIMESTAMP ===
        if self.status and self.status != previous_status:
            timestamp_field = self.STATUS_TIMESTAMP_MAP.get(self.status)
            if timestamp_field and not getattr(self, timestamp_field):
                setattr(self, timestamp_field, timezone.now())
        
        super().save(*args, **kwargs)

        if (
            self.status == Order.Status.COMPLETED and
            self.payment_status and
            previous_status != Order.Status.COMPLETED
        ):
            self._update_coffee_shop_stats()

class OrderItem(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    
    # Связь с рецептом
    recipe = models.ForeignKey('recipes.Recipe', on_delete=models.PROTECT, null=True, blank=True)
    recipe_name = models.CharField(max_length=255)
    recipe_category = models.CharField(max_length=50, blank=True)
    
    # Детали позиции
    quantity = models.PositiveIntegerField(default=1)
    unit_price = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.00'))],
        blank=True,
        null=True
    )
    
    # Модификации
    customizations = models.JSONField(default=list, blank=True)  # [{option: "extra_shot", price: 50}, ...]
    
    # Расчет стоимости
    item_subtotal = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0.00'))
    item_discount = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0.00'))
    item_total = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0.00'))
    
    # Статус приготовления
    preparation_status = models.CharField(max_length=20, default='pending', choices=[
        ('pending', 'Ожидает'),
        ('preparing', 'Готовится'),
        ('ready', 'Готово'),
        ('served', 'Подано'),
    ])
    prepared_by = models.UUIDField(null=True, blank=True)
    prepared_at = models.DateTimeField(null=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'order_items'
        verbose_name = 'Позиция заказа'
        verbose_name_plural = 'Позиции заказов'
        ordering = ['order', 'created_at']
    
    def __str__(self):
        return f"{self.recipe_name} x{self.quantity} (Order #{self.order.order_number})"
    
    def save(self, *args, **kwargs):
        if self.recipe and not self.unit_price:
            self.unit_price = self.recipe.price
            self.recipe_category = self.recipe.category


        if self.unit_price is None:
            raise ValueError("unit_price cannot be None")

        # Расчет стоимости
        customizations_total = Decimal('0.00')
        for custom in self.customizations:
            customizations_total += Decimal(str(custom.get('price', 0)))
        
        self.item_subtotal = (self.unit_price * self.quantity) + customizations_total
        self.item_total = self.item_subtotal - self.item_discount
        
        super().save(*args, **kwargs)
        
        # Обновление суммы заказа
        if self.order:
            self.order.subtotal = sum(item.item_subtotal for item in self.order.items.all())
            self.order.save()