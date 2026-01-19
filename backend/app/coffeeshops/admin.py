from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse
from .models import CoffeeShop, CoffeeShopSettings

class CoffeeShopSettingsInline(admin.StackedInline):
    model = CoffeeShopSettings
    can_delete = False
    extra = 0
    max_num = 1
    verbose_name_plural = 'Настройки кофейни'
    fieldsets = (
        ('Финансовые настройки', {
            'fields': ('tax_rate', 'service_charge', 'rounding_policy')
        }),
        ('Настройки меню', {
            'fields': ('menu_version', 'special_offers', 'seasonal_menu')
        }),
        ('Настройки поставок', {
            'fields': ('preferred_supplier_ids', 'delivery_days', 'min_stock_level')
        }),
        ('Настройки персонала', {
            'fields': ('shift_duration_hours', 'breaks_enabled')
        }),
        ('Системные настройки', {
            'fields': ('pos_system_version', 'receipt_template')
        }),
    )

@admin.register(CoffeeShop)
class CoffeeShopAdmin(admin.ModelAdmin):
    list_display = ('name', 'shop_code', 'region_name', 'status', 'phone', 'total_orders')
    list_filter = ('status', 'region__city', 'created_at')
    search_fields = ('name', 'shop_code', 'address', 'phone')
    ordering = ('region__city__name', 'region__name', 'shop_code')
    list_per_page = 20
    readonly_fields = ('shop_code', 'created_at', 'updated_at', 'total_orders', 'total_revenue')
    inlines = [CoffeeShopSettingsInline]
    fieldsets = (
        ('Основная информация', {
            'fields': ('shop_code', 'name', 'region', 'status')
        }),
        ('Контактная информация', {
            'fields': ('address', 'phone', 'email')
        }),
        ('Площади и размеры', {
            'fields': ('total_area', 'kitchen_area'),
            'classes': ('collapse',)
        }),
        ('Управление', {
            'fields': ('manager',),
            'classes': ('collapse',)
        }),
        ('Финансовые показатели', {
            'fields': ('monthly_target','total_orders', 'total_revenue'),
            'classes': ('collapse',)
        }),
        ('Даты', {
            'fields': ('opened_at', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def region_name(self, obj):
        if obj.region:
            return f"{obj.region.city.name} - {obj.region.name}"
        return "Нет региона"
    region_name.short_description = 'Город/Район'
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('region', 'region__city')