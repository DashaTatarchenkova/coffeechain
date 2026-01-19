# backend/app/clients/models.py
from django.db import models
import uuid

class Client(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    client_id = models.CharField(max_length=20, unique=True, db_index=True)  # CLI-MOS-001
    name = models.CharField(max_length=150)
    
    # Связь с пользователем
    user = models.OneToOneField(
        'users.CustomUser',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='client_profile'
    )

    # Контактная информация
    phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    
    # Статистика покупок
    total_orders = models.PositiveIntegerField(default=0)
    total_spent = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    average_order_value = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    
    # Статус
    status = models.CharField(max_length=20, choices=[
        ('is_active', 'активный'),
        ('non_active', 'потеряный')
    ], default='is_active')
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'clients'
        verbose_name = 'Клиент'
        verbose_name_plural = 'Клиенты'
        ordering = ['name']
        indexes = [
            models.Index(fields=['phone']),
            models.Index(fields=['email']),
        ]
    
    def __str__(self):
        return f"{self.name} ({self.client_id})"
    
    def save(self, *args, **kwargs):
        if not self.client_id:
            # Использовать агрегацию для поиска максимального номера
            last_num = Client.objects.aggregate(
                max_id=models.Max('client_id')
            )['max_id']
            
            if last_num:
                try:
                    # Извлекаем число из формата CLI-000001
                    current_num = int(last_num.split('-')[-1])
                    next_num = current_num + 1
                except (ValueError, IndexError):
                    next_num = 1
            else:
                next_num = 1
            
            self.client_id = f"CLI-{next_num:06d}"
        
        super().save(*args, **kwargs)