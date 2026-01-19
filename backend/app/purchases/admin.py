from django.contrib import admin
from django.utils.html import format_html
from .models import Purchase, PurchaseItem

class PurchaseItemInline(admin.TabularInline):
    model = PurchaseItem
    extra = 0
    readonly_fields = ('product_name', 'item_subtotal', 'item_total')
    fields = ('product', 'product_name', 'ordered_quantity', 'received_quantity', 'unit_price', 
             'discount_percentage', 'item_subtotal', 'item_total', 'receiving_status', 'quality_check')

@admin.register(Purchase)
class PurchaseAdmin(admin.ModelAdmin):
    list_display = ('purchase_number', 'supplier_name', 'status', 'purchase_type', 'total_price', 
                   'payment_status', 'expected_delivery_date', 'created_at')
    list_filter = ('status', 'purchase_type', 'payment_status', 'priority', 'created_at')
    search_fields = ('purchase_number', 'supplier_name', 'invoice_number')
    ordering = ('-created_at',)
    list_per_page = 30
    readonly_fields = ('purchase_number', 'created_at', 'updated_at', 'subtotal', 'total_price',
                      'order_date', 'actual_delivery_date', 'paid_amount')
    inlines = [PurchaseItemInline]
    fieldsets = (
        ('Основная информация', {
            'fields': ('purchase_number', 'supplier', 'supplier_name', 'purchase_type', 'status', 'priority')
        }),
        ('Локация и даты', {
            'fields': ('destination_shop_id', 'destination_warehouse_id', 'order_date', 
                      'expected_delivery_date', 'actual_delivery_date')
        }),
        ('Стоимость', {
            'fields': ('subtotal', 'tax_amount', 'shipping_cost', 'discount_amount', 'total_price')
        }),
        ('Оплата', {
            'fields': ('payment_terms', 'payment_due_date', 'payment_status', 'paid_amount')
        }),
        ('Документация', {
            'fields': ('invoice_number', 'delivery_note'),
            'classes': ('collapse',)
        }),
        ('Ответственные', {
            'fields': ('requested_by', 'approved_by', 'received_by'),
            'classes': ('collapse',)
        }),
        ('Примечания', {
            'fields': ('notes', 'rejection_reason'),
            'classes': ('collapse',)
        }),
        ('Метаданные', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('supplier')

@admin.register(PurchaseItem)
class PurchaseItemAdmin(admin.ModelAdmin):
    list_display = ('id', 'purchase_number', 'product_name', 'ordered_quantity', 'received_quantity', 
                   'unit_price', 'item_total', 'receiving_status')
    list_filter = ('receiving_status', 'quality_check', 'created_at')
    search_fields = ('purchase__purchase_number', 'product_name')
    ordering = ('-created_at',)
    list_per_page = 30
    readonly_fields = ('created_at', 'updated_at', 'item_subtotal', 'item_total')
    fieldsets = (
        ('Основная информация', {
            'fields': ('purchase', 'product', 'product_name', 'product_unit')
        }),
        ('Количество', {
            'fields': ('ordered_quantity', 'received_quantity', 'unit')
        }),
        ('Цена', {
            'fields': ('unit_price', 'discount_percentage')
        }),
        ('Стоимость', {
            'fields': ('item_subtotal', 'item_tax', 'item_total')
        }),
        ('Статус и качество', {
            'fields': ('receiving_status', 'quality_check', 'quality_notes')
        }),
        ('Дополнительная информация', {
            'fields': ('batch_number', 'expiry_date'),
            'classes': ('collapse',)
        }),
        ('Метаданные', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def purchase_number(self, obj):
        return obj.purchase.purchase_number
    purchase_number.short_description = 'Номер закупки'
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('purchase', 'product')