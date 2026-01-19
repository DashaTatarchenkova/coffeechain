# backend/app/cities/models.py
from django.db import models
import uuid

class City(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    city_code = models.CharField(max_length=10, unique=True, db_index=True)
    name = models.CharField(max_length=100)
    country = models.CharField(max_length=100, default='Россия')
    timezone = models.CharField(max_length=50, default='Europe/Moscow')
    currency = models.CharField(max_length=3, default='RUB')
    is_active = models.BooleanField(default=True)
    
    # Контактная информация для региона
    regional_manager_id = models.UUIDField(null=True, blank=True)
    regional_office_address = models.TextField(blank=True)
    regional_phone = models.CharField(max_length=20, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'cities'
        verbose_name = 'Город'
        verbose_name_plural = 'Города'
        ordering = ['country', 'name']
    
    def __str__(self):
        return f"{self.name}, {self.country}"