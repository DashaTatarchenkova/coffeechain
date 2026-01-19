from django.contrib import admin
from django.utils.html import format_html
from .models import ProductCategory, Product, ProductPriceHistory

class ProductPriceHistoryInline(admin.TabularInline):
    model = ProductPriceHistory
    extra = 0
    readonly_fields = ('effective_date', 'created_at')
    fields = ('purchase_price', 'effective_date', 'supplier_id')

@admin.register(ProductCategory)
class ProductCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'category_code', 'product_type', 'parent_category', 'unit_of_measure', 'is_perishable')
    list_filter = ('product_type', 'is_perishable')
    search_fields = ('name', 'category_code')
    ordering = ('name',)
    fieldsets = (
        ('Основная информация', {
            'fields': ('category_code', 'name', 'parent_category', 'description')
        }),
        ('Классификация', {
            'fields': ('product_type', 'unit_of_measure')
        }),
        ('Учет', {
            'fields': ('is_perishable', 'shelf_life_days')
        }),
    )

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'product_code', 'category', 'amount', 'unit', 'purchase_price', 'status', 'is_active')
    list_filter = ('category', 'status', 'is_active', 'is_perishable', 'requires_refrigeration')
    search_fields = ('name', 'product_code', 'barcode', 'sku')
    ordering = ('category__name', 'name')
    list_per_page = 30
    readonly_fields = ('product_code', 'created_at', 'updated_at', 'average_cost', 'last_purchase_price')
    inlines = [ProductPriceHistoryInline]
    fieldsets = (
        ('Основная информация', {
            'fields': ('product_code', 'name', 'category', 'description', 'barcode', 'sku')
        }),
        ('Количество и стоимость', {
            'fields': ('amount', 'unit', 'purchase_price', 'average_cost', 'last_purchase_price')
        }),
        ('Управление запасами', {
            'fields': ('min_stock_level', 'reorder_point', 'max_stock_level', 'lead_time_days')
        }),
        ('Срок годности', {
            'fields': ('is_perishable', 'shelf_life_days', 'requires_refrigeration')
        }),
        ('Статус и поставщики', {
            'fields': ('status', 'is_active', 'preferred_supplier_id', 'alternative_supplier_ids')
        }),
        ('Размеры и хранение', {
            'fields': ('weight', 'volume', 'dimensions', 'storage_conditions', 'storage_location'),
            'classes': ('collapse',)
        }),
        ('Использование', {
            'fields': ('used_in_recipes', 'monthly_consumption'),
            'classes': ('collapse',)
        }),
        ('Технические характеристики', {
            'fields': ('specifications',),
            'classes': ('collapse',)
        }),
        ('Метаданные', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('category')

@admin.register(ProductPriceHistory)
class ProductPriceHistoryAdmin(admin.ModelAdmin):
    list_display = ('product', 'purchase_price', 'effective_date', 'supplier_id')
    list_filter = ('effective_date',)
    search_fields = ('product__name', 'product__product_code')
    ordering = ('-effective_date',)
    fields = ('product', 'purchase_price', 'effective_date', 'supplier_id')