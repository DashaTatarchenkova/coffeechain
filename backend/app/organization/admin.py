from django.contrib import admin
from django.utils.html import format_html
from .models import Organization, NetworkSettings

class NetworkSettingsInline(admin.StackedInline):
    model = NetworkSettings
    can_delete = False
    extra = 0
    max_num = 1
    verbose_name_plural = 'Настройки сети'
    fieldsets = (
        ('Настройки документов', {
            'fields': ('order_prefix', 'invoice_prefix', 'receipt_prefix')
        }),
        ('Настройки времени работы', {
            'fields': ('shop_open_time', 'shop_close_time', 'delivery_hours_start', 'delivery_hours_end')
        }),
        ('Настройки оплаты', {
            'fields': ('default_tax_rate', 'service_charge_rate', 'rounding_method')
        }),
        ('Настройки запасов', {
            'fields': ('low_stock_threshold', 'critical_stock_threshold', 'auto_reorder_enabled')
        }),
        ('Настройки уведомлений', {
            'fields': ('notify_on_low_stock', 'notify_on_order_completion', 'notify_on_delivery_delay')
        }),
        ('Интеграции', {
            'fields': ('pos_integration', 'payment_gateways'),
            'classes': ('collapse',)
        }),
    )

@admin.register(Organization)
class OrganizationAdmin(admin.ModelAdmin):
    list_display = ('name', 'legal_name', 'phone', 'email', 'default_currency')
    search_fields = ('name', 'legal_name', 'tax_id')
    inlines = [NetworkSettingsInline]
    fieldsets = (
        ('Основная информация', {
            'fields': ('name', 'legal_name')
        }),
        ('Контактная информация', {
            'fields': ('address', 'phone', 'email')
        }),
        ('Реквизиты', {
            'fields': ('tax_id', 'registration_number', 'bank_details')
        }),
        ('Настройки сети', {
            'fields': ('default_currency', 'default_timezone', 'fiscal_year_start')
        }),
        ('Брендинг', {
            'fields': ('logo_url', 'primary_color', 'secondary_color'),
            'classes': ('collapse',)
        }),
        ('Метаданные', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )