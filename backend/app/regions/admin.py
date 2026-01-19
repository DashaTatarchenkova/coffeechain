from django.contrib import admin
from django.utils.html import format_html
from .models import Region

@admin.register(Region)
class RegionAdmin(admin.ModelAdmin):
    list_display = ('name', 'city_name', 'region_code', 'region_type', 'total_shops', 'is_active')
    list_filter = ('city', 'region_type', 'is_active')
    search_fields = ('name', 'region_code', 'city__name')
    ordering = ('city__name', 'name')
    list_per_page = 20
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Основная информация', {
            'fields': ('region_code', 'name', 'city', 'region_type', 'is_active')
        }),
        ('Управление районом', {
            'fields': ('area_manager_id', 'total_shops', 'average_income'),
            'classes': ('collapse',)
        }),
        ('Настройки района', {
            'fields': ('delivery_hub_id', 'delivery_schedule'),
            'classes': ('collapse',)
        }),
        ('Метаданные', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def city_name(self, obj):
        return obj.city.name if obj.city else "Нет города"
    city_name.short_description = 'Город'
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('city')