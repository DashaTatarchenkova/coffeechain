# backend/app/regions/models.py
from django.db import models
import uuid

class Region(models.Model):
    class RegionType(models.TextChoices):
        CENTRAL = 'central', 'Центральный'
        RESIDENTIAL = 'residential', 'Спальный район'
        BUSINESS = 'business', 'Деловой район'
        SHOPPING = 'shopping', 'Торговый центр'
        SUBURBAN = 'suburban', 'Пригород'
        TRANSPORT = 'transport', 'Транспортный узел'
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    region_code = models.CharField(max_length=10, unique=True, db_index=True)
    name = models.CharField(max_length=100)
    city = models.ForeignKey('cities.City', on_delete=models.CASCADE, related_name='regions')
    region_type = models.CharField(max_length=20, choices=RegionType.choices, default=RegionType.RESIDENTIAL)
    
    # Управление районом
    area_manager_id = models.UUIDField(null=True, blank=True)  # Ссылка на сотрудника
    total_shops = models.PositiveIntegerField(default=0)
    average_income = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    
    # Настройки района
    delivery_hub_id = models.UUIDField(null=True, blank=True)  # Центральный склад района
    delivery_schedule = models.JSONField(default=dict, blank=True)  # Расписание поставок
    
    is_active = models.BooleanField(default=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'regions'
        verbose_name = 'Район'
        verbose_name_plural = 'Районы'
        ordering = ['city__name', 'name']
        indexes = [
            models.Index(fields=['city', 'region_type']),
        ]
    
    def __str__(self):
        return f"{self.name} ({self.city.name})"