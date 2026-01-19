# backend/app/organization/models.py
from django.db import models
import uuid

class Organization(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=200)
    legal_name = models.CharField(max_length=255, blank=True)
    
    # Контактная информация
    address = models.TextField()
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    
    # Реквизиты
    tax_id = models.CharField(max_length=50, blank=True)  # ИНН
    registration_number = models.CharField(max_length=100, blank=True)
    bank_details = models.JSONField(default=dict, blank=True)
    
    # Настройки сети
    default_currency = models.CharField(max_length=3, default='RUB')
    default_timezone = models.CharField(max_length=50, default='Europe/Moscow')
    fiscal_year_start = models.DateField(null=True, blank=True)
    
    # Логотип и брендинг
    logo_url = models.URLField(blank=True)
    primary_color = models.CharField(max_length=7, default='#1a73e8')
    secondary_color = models.CharField(max_length=7, default='#34a853')
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'organization'
        verbose_name = 'Организация'
        verbose_name_plural = 'Организация'
    
    def __str__(self):
        return self.name

class NetworkSettings(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    organization = models.OneToOneField(Organization, on_delete=models.CASCADE, related_name='org_settings')
    
    # Настройки заказов
    order_prefix = models.CharField(max_length=10, default='ORD')
    invoice_prefix = models.CharField(max_length=10, default='INV')
    receipt_prefix = models.CharField(max_length=10, default='RCP')
    
    # Настройки времени
    shop_open_time = models.TimeField(default='08:00')
    shop_close_time = models.TimeField(default='22:00')
    delivery_hours_start = models.TimeField(default='10:00')
    delivery_hours_end = models.TimeField(default='21:00')
    
    # Настройки оплаты
    default_tax_rate = models.DecimalField(max_digits=5, decimal_places=2, default=20.0)
    service_charge_rate = models.DecimalField(max_digits=5, decimal_places=2, default=0.0)
    rounding_method = models.CharField(max_length=20, default='nearest')
    
    # Настройки запасов
    low_stock_threshold = models.DecimalField(max_digits=5, decimal_places=2, default=20.0)
    critical_stock_threshold = models.DecimalField(max_digits=5, decimal_places=2, default=10.0)
    auto_reorder_enabled = models.BooleanField(default=True)
    
    # Настройки уведомлений
    notify_on_low_stock = models.BooleanField(default=True)
    notify_on_order_completion = models.BooleanField(default=True)
    notify_on_delivery_delay = models.BooleanField(default=True)
    
    # Интеграции
    pos_integration = models.JSONField(default=dict, blank=True)
    payment_gateways = models.JSONField(default=list, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'network_settings'
    
    def __str__(self):
        return f"Settings for {self.organization.name}"