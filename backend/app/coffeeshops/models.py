# backend/app/coffeeshops/models.py
from django.db import models
from staff.models import Staff
import uuid

class CoffeeShop(models.Model):
    class ShopStatus(models.TextChoices):
        ACTIVE = 'active', 'Активна'
        TEMPORARY_CLOSED = 'temporary_closed', 'Временно закрыта'
        RENOVATION = 'renovation', 'На ремонте'
        CLOSED = 'closed', 'Закрыта'
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    shop_code = models.CharField(max_length=20, unique=True, db_index=True)  # MOS-CENTER-001
    name = models.CharField(max_length=200)
    region = models.ForeignKey('regions.Region', on_delete=models.CASCADE, related_name='shops')
    
    # Основная информация
    address = models.TextField()
    phone = models.CharField(max_length=20)
    email = models.EmailField(blank=True)
    status = models.CharField(max_length=20, choices=ShopStatus.choices, default=ShopStatus.ACTIVE)
    
    # Вместимость и площадь
    total_area = models.DecimalField(max_digits=6, decimal_places=2, default=50.0)  # кв.м.
    kitchen_area = models.DecimalField(max_digits=6, decimal_places=2, default=15.0)
    
    # Управление
    manager = models.ForeignKey(
        Staff,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='managed_shops',
        limit_choices_to={'network_role': 'shop_manager'}
    )
    
    # Финансовые показатели
    monthly_target = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    total_orders = models.PositiveIntegerField(default=0)
    total_revenue = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    
    created_at = models.DateTimeField(auto_now_add=True)
    opened_at = models.DateField(null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'coffee_shops'
        verbose_name = 'Кофейня'
        verbose_name_plural = 'Кофейни'
        ordering = ['region__city__name', 'region__name', 'shop_code']
        indexes = [
            models.Index(fields=['region']),
            models.Index(fields=['status']),
        ]
    
    def __str__(self):
        return f"{self.name} ({self.shop_code})"
    
    @property
    def city(self):
        """Получить city через регион"""
        return self.region.city if self.region else None
    
    def save(self, *args, **kwargs):
        if not self.shop_code:
            if self.region_id:
                # Найти максимальный номер в этом регионе
                shops_in_region = CoffeeShop.objects.filter(region_id=self.region_id)
                max_code = shops_in_region.aggregate(
                    max_code=models.Max('shop_code')
                )['max_code']
                
                if max_code:
                    try:
                        current_num = int(max_code.split('-')[-1])
                        next_num = current_num + 1
                    except (ValueError, IndexError):
                        next_num = 1
                else:
                    next_num = 1
            else:
                next_num = 1
            
            # Генерация префиксов (если регион/город доступны)
            city_code = "UNK"
            region_code = "REG"
            
            if hasattr(self, 'region') and self.region and self.region.city:
                city_code = self.region.city.city_code[:3].upper()
                region_code = self.region.region_code[4:].upper()
            
            self.shop_code = f"{city_code}-{region_code}-{next_num:03d}"
        
        super().save(*args, **kwargs)

# Настройки кофейни
class CoffeeShopSettings(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    coffee_shop = models.OneToOneField(CoffeeShop, on_delete=models.CASCADE, related_name='settings')
    
    # Финансовые настройки
    tax_rate = models.DecimalField(max_digits=5, decimal_places=2, default=20.0)  # НДС/налог
    service_charge = models.DecimalField(max_digits=5, decimal_places=2, default=0.0)  # Обслуживание
    rounding_policy = models.CharField(max_length=20, default='nearest', choices=[
        ('nearest', 'Ближайшее'),
        ('up', 'Вверх'),
        ('down', 'Вниз'),
        ('none', 'Без округления'),
    ])
    
    # Настройки меню
    menu_version = models.CharField(max_length=50, default='standard')
    special_offers = models.JSONField(default=list, blank=True)
    seasonal_menu = models.BooleanField(default=False)
    
    # Настройки поставок
    preferred_supplier_ids = models.JSONField(default=list, blank=True)
    delivery_days = models.JSONField(default=list, blank=True)  # [1,3,5] для пн,ср,пт
    min_stock_level = models.JSONField(default=dict, blank=True)  # {product_id: min_level}
    
    # Настройки персонала
    shift_duration_hours = models.IntegerField(default=8)
    breaks_enabled = models.BooleanField(default=True)
    
    # Системные настройки
    pos_system_version = models.CharField(max_length=20, default='v2.0')
    receipt_template = models.CharField(max_length=50, default='standard')
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'coffee_shop_settings'
    
    def __str__(self):
        return f"Settings for {self.coffee_shop.name}"