from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse
from .models import Order, OrderItem

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ('recipe_name', 'unit_price', 'item_subtotal', 'item_total')
    fields = ('recipe', 'recipe_name', 'quantity', 'unit_price', 'customizations', 'item_subtotal', 'item_total')
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('recipe')

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('order_number', 'client_name', 'coffee_shop_name', 'status', 'order_type', 
                   'total_amount', 'payment_status', 'order_date')
    list_filter = ('status', 'order_type', 'payment_status', 'source', 'coffee_shop', 'created_at')
    search_fields = ('order_number', 'client_name', 'payment_reference')
    ordering = ('-order_date',)
    list_per_page = 50
    readonly_fields = ('order_number', 'created_at', 'updated_at', 'subtotal', 'total_amount', 'order_date',
                      'confirmed_at', 'preparing_at', 'ready_at', 'completed_at', 'cancelled_at', 'paid_at')
    inlines = [OrderItemInline]
    fieldsets = (
        ('Основная информация', {
            'fields': ('order_number', 'client', 'client_name', 'coffee_shop', 'order_type', 'status')
        }),
        ('Временные метки', {
            'fields': ( 'confirmed_at', 'preparing_at', 'ready_at', 'completed_at', 'cancelled_at')
        }),
        ('Оплата', {
            'fields': ('payment_status', 'payment_method', 'payment_reference', 'paid_at')
        }),
        ('Стоимость', {
            'fields': ('subtotal', 'tax_amount', 'service_charge', 'discount_amount', 'total_amount')
        }),
        ('Персонал', {
            'fields': ('cashier_id', 'barista_id'),
            'classes': ('collapse',)
        }),
        ('Системные поля', {
            'fields': ('source', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def coffee_shop_name(self, obj):
        if obj.coffee_shop:
            return obj.coffee_shop.name
        return "Не указана"
    coffee_shop_name.short_description = 'Кофейня'
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('client', 'coffee_shop')

@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ('id', 'order_number', 'recipe_name', 'quantity', 'unit_price', 'item_total', 'preparation_status')
    list_filter = ('preparation_status', 'created_at')
    search_fields = ('order__order_number', 'recipe_name')
    ordering = ('-created_at',)
    list_per_page = 30
    readonly_fields = ('created_at', 'updated_at', 'item_subtotal', 'item_total', 'prepared_at')
    fieldsets = (
        ('Основная информация', {
            'fields': ('order', 'recipe', 'recipe_name', 'recipe_category')
        }),
        ('Детали позиции', {
            'fields': ('quantity', 'unit_price', 'customizations')
        }),
        ('Расчет стоимости', {
            'fields': ('item_subtotal', 'item_discount', 'item_total')
        }),
        ('Статус приготовления', {
            'fields': ('preparation_status', 'prepared_by', 'prepared_at')
        }),
        ('Метаданные', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def order_number(self, obj):
        return obj.order.order_number
    order_number.short_description = 'Номер заказа'
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('order', 'recipe')