# backend/app/users/models.py
from django.db import models
from django.contrib.auth.models import AbstractUser
import uuid

from django.contrib.auth.models import UserManager

class CustomUserManager(UserManager):
    def create_superuser(self, username, email=None, password=None, **extra_fields):
        extra_fields.setdefault('user_type', 'admin')
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)

        if not password:
            raise ValueError('Superuser must have a password')

        return self._create_user(username, email, password, **extra_fields)

class CustomUser(AbstractUser):
    objects = CustomUserManager()
    """Единая модель пользователя для всей системы"""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    # Типы пользователей
    USER_TYPE_CHOICES = [
        ('staff', 'Сотрудник'),
        ('client', 'Клиент'),
        ('admin', 'Администратор'),
        ('manager', 'Менеджер'),
    ]

    user_type = models.CharField(
        max_length=20,
        choices=USER_TYPE_CHOICES,
        default='client'
    )

    # Общие поля для всех пользователей
    phone = models.CharField(max_length=20, unique=True, null=True, blank=True)
    
    # Демографические данные
    date_of_birth = models.DateField(null=True, blank=True)
    avatar_url = models.URLField(blank=True)
    
    # Технические поля
    last_login_ip = models.GenericIPAddressField(null=True, blank=True)
    password_changed_at = models.DateTimeField(null=True, blank=True)
    
    # Метаданные
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    # Исправляем конфликты с группами и разрешениями
    groups = models.ManyToManyField(
        'auth.Group',
        verbose_name='groups',
        blank=True,
        help_text='The groups this user belongs to.',
        related_name='customuser_set',  # Исправление конфликта
        related_query_name='customuser'
    )
    
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        verbose_name='user permissions',
        blank=True,
        help_text='Specific permissions for this user.',
        related_name='customuser_set',  # Исправление конфликта
        related_query_name='customuser'
    )
    
    class Meta:
        db_table = 'users'
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'
        ordering = ['-date_joined']
    
    def save(self, *args, **kwargs):
        # синхронизация ролей
        if self.user_type == 'admin':
            self.is_staff = True
            self.is_superuser = True
        elif self.user_type in ['staff', 'manager']:
            self.is_staff = True
            self.is_superuser = False
        else:
            self.is_staff = False
            self.is_superuser = False

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.email or self.username} ({self.get_user_type_display()})"
    
    
    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}".strip()