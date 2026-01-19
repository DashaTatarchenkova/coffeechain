# backend/app/staff/models.py
from django.db import models
from django.contrib.auth.models import AbstractUser
import uuid

class Staff(models.Model):
    class NetworkRole(models.TextChoices):
        REGIONAL_DIRECTOR = 'regional_director', 'Региональный директор'
        SHOP_MANAGER = 'shop_manager', 'Управляющий кофейней'
        BARISTA = 'barista', 'Бариста'
        CASHIER = 'cashier', 'Кассир'
    
    class Shift(models.TextChoices):
        MORNING = 'morning', 'Утренняя (7:30-16:00)'
        DAY = 'day', 'Дневная (16:00-23:30)'
        FLEXIBLE = 'flexible', 'Гибкий график'
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    employee_id = models.CharField(max_length=20, unique=True, db_index=True)  # EMP-MOS-001
    name = models.CharField(max_length=255)
    surname = models.CharField(max_length=255)
    patronymic = models.CharField(max_length=255, blank=True)  # Отчество

    # Связь с пользователем
    user = models.OneToOneField(
        'users.CustomUser',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='staff_profile'
    )
    
    # Работа
    network_role = models.CharField(max_length=50, choices=NetworkRole.choices)
    shift = models.CharField(max_length=50, choices=Shift.choices, default=Shift.DAY)
    
    # Привязка к кофейне/региону
    coffee_shop = models.ForeignKey('coffeeshops.CoffeeShop', on_delete=models.SET_NULL, 
                                   null=True, blank=True, related_name='staff_members')
    
    # Контактная информация
    personal_phone = models.CharField(max_length=20)
    work_phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField()
    
    # Трудовая информация
    hire_date = models.DateField()
    employment_type = models.CharField(max_length=20, choices=[
        ('full_time', 'Полная занятость'),
        ('part_time', 'Частичная занятость'),
        ('temporary', 'Временная'),
        ('contract', 'Договор'),
    ], default='full_time')
    
    salary = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    hourly_rate = models.DecimalField(max_digits=6, decimal_places=2, null=True, blank=True)
    
    # Статус
    status = models.CharField(max_length=20, choices=[
        ('is_active', 'активен'),
        ('non_active', 'не активен'),
        ('on_vacation', 'в отпуске'),
        ('on_sick_leave', 'на больничном')
    ], default='is_active')
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'staff'
        verbose_name = 'Сотрудник'
        verbose_name_plural = 'Сотрудники'
        ordering = ['surname', 'name']
        indexes = [
            models.Index(fields=['coffee_shop', 'status']),
        ]
    
    def __str__(self):
        return f"{self.surname} {self.name} ({self.get_network_role_display()})"
    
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

    def save(self, *args, **kwargs):
        # Автогенерация employee_id
        if not self.employee_id:
            city_prefix = "EMP"
            if self.city_id:
                # Здесь можно получить код города из Cities Service
                city_prefix = "EMP"
            
            last_employee = (
                Staff.objects
                .filter(coffee_shop__region__city_id=self.city_id)
                .order_by('employee_id')
                .last()
            )
            next_num = 1
            if last_employee and last_employee.employee_id:
                try:
                    last_num = int(last_employee.employee_id.split('-')[-1])
                    next_num = last_num + 1
                except:
                    pass
            
            self.employee_id = f"{city_prefix}-{next_num:04d}"
        
        super().save(*args, **kwargs)

# График работы сотрудника
class StaffSchedule(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    staff = models.ForeignKey(Staff, on_delete=models.CASCADE, related_name='schedules')
    
    week_start = models.DateField()  # Начало недели
    schedule = models.JSONField()  # {day: {"shift": "morning", "hours": 8, "start": "08:00", "end": "16:00"}}
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'staff_schedules'
        unique_together = ['staff', 'week_start']
    
    def __str__(self):
        return f"Schedule for {self.staff.name} week {self.week_start}"