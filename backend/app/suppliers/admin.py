from django.contrib import admin
from django.utils.html import format_html
from .models import Supplier, SupplierProduct

class SupplierProductInline(admin.TabularInline):
    model = SupplierProduct
    extra = 0
    readonly_fields = ('supplier_product_code',)
    fields = ('product', 'supplier_product_code', 'unit_price', 'min_order_quantity', 'available_quantity')

@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):
    list_display = ('name', 'supplier_code', 'supplier_type', 'status', 'phone', 'email', 
                   'total_orders', 'total_spent', 'last_order_date')
    list_filter = ('supplier_type', 'status', 'country', 'created_at')
    search_fields = ('name', 'supplier_code', 'tax_id', 'phone', 'email')
    ordering = ('name',)
    list_per_page = 30
    readonly_fields = ('supplier_code', 'created_at', 'updated_at', 'total_orders', 'total_spent', 'last_order_date')
    inlines = [SupplierProductInline]
    fieldsets = (
        ('Основная информация', {
            'fields': ('supplier_code', 'name', 'supplier_type', 'status')
        }),
        ('Контактная информация', {
            'fields': ('contact_person', 'phone', 'email', 'website')
        }),
        ('Адрес', {
            'fields': ('address', 'postal_code', 'country')
        }),
        ('Реквизиты', {
            'fields': ('tax_id', 'legal_name', 'bank_details')
        }),
        ('Специализация', {
            'fields': ('product_categories', 'specialties')
        }),
        ('Условия работы', {
            'fields': ('payment_terms', 'minimum_order_value', 'delivery_time_days', 'return_policy')
        }),
        ('Статистика', {
            'fields': ('total_orders', 'total_spent', 'last_order_date')
        }),
        ('Контактные лица', {
            'fields': ('sales_contact', 'support_contact'),
            'classes': ('collapse',)
        }),
        ('Документы', {
            'fields': ('contract_number', 'contract_start', 'contract_end'),
            'classes': ('collapse',)
        }),
        ('Метаданные', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

@admin.register(SupplierProduct)
class SupplierProductAdmin(admin.ModelAdmin):
    list_display = ('supplier_name', 'product_name', 'supplier_product_code', 'unit_price', 
                   'min_order_quantity', 'available_quantity')
    list_filter = ('supplier', 'product__category')
    search_fields = ('supplier__name', 'product__name', 'supplier_product_code')
    ordering = ('supplier__name', 'product__name')
    
    def supplier_name(self, obj):
        return obj.supplier.name
    supplier_name.short_description = 'Поставщик'
    
    def product_name(self, obj):
        return obj.product.name
    product_name.short_description = 'Продукт'
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('supplier', 'product')