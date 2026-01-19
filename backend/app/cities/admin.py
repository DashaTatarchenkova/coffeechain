from django.contrib import admin
from django.utils.html import format_html
from .models import City

@admin.register(City)
class CityAdmin(admin.ModelAdmin):
    list_display = ('name', 'country', 'city_code', 'timezone', 'currency', 'is_active')
    list_filter = ('country', 'is_active', 'timezone')
    search_fields = ('name', 'city_code', 'country')
    ordering = ('country', 'name')
    list_per_page = 20
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Основная информация', {
            'fields': ('city_code', 'name', 'country', 'timezone', 'currency', 'is_active')
        }),
        ('Контактная информация', {
            'fields': ('regional_manager_id', 'regional_office_address', 'regional_phone'),
            'classes': ('collapse',)
        }),
        ('Метаданные', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )