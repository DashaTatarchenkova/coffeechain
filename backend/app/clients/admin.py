from django.contrib import admin
from django.utils.html import format_html
from .models import Client

@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ('name', 'client_id', 'phone', 'email', 'total_orders', 'total_spent', 'status')
    list_filter = ('status', 'created_at')
    search_fields = ('name', 'client_id', 'phone', 'email')
    ordering = ('name',)
    list_per_page = 20
    readonly_fields = ('client_id', 'created_at', 'updated_at', 'total_orders', 'total_spent', 'average_order_value')
    fieldsets = (
        ('Основная информация', {
            'fields': ('client_id', 'name', 'user', 'status')
        }),
        ('Контактная информация', {
            'fields': ('phone', 'email')
        }),
        ('Статистика покупок', {
            'fields': ('total_orders', 'total_spent', 'average_order_value'),
            'classes': ('collapse',)
        }),
        ('Метаданные', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('user')