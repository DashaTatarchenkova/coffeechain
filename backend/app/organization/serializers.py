# backend/app/organization/serializers.py
from rest_framework import serializers
from .models import Organization, NetworkSettings

class OrganizationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Organization
        fields = [
            'id', 'name', 'legal_name', 'address', 'phone', 'email',
            'tax_id', 'registration_number', 'bank_details',
            'default_currency', 'default_timezone', 'fiscal_year_start',
            'logo_url', 'primary_color', 'secondary_color',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

class NetworkSettingsSerializer(serializers.ModelSerializer):
    class Meta:
        model = NetworkSettings
        fields = [
            'id', 'organization', 'order_prefix', 'invoice_prefix', 'receipt_prefix',
            'shop_open_time', 'shop_close_time', 'delivery_hours_start', 'delivery_hours_end',
            'default_tax_rate', 'service_charge_rate', 'rounding_method',
            'low_stock_threshold', 'critical_stock_threshold', 'auto_reorder_enabled',
            'notify_on_low_stock', 'notify_on_order_completion', 'notify_on_delivery_delay',
            'pos_integration', 'payment_gateways',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

class NetworkStatsSerializer(serializers.Serializer):
    total_shops = serializers.IntegerField()
    active_shops = serializers.IntegerField()
    total_cities = serializers.IntegerField()
    total_regions = serializers.IntegerField()
    total_staff = serializers.IntegerField()
    total_clients = serializers.IntegerField()
    total_orders = serializers.IntegerField()
    total_revenue = serializers.DecimalField(max_digits=14, decimal_places=2)
    monthly_revenue = serializers.DecimalField(max_digits=12, decimal_places=2)
    average_order_value = serializers.DecimalField(max_digits=8, decimal_places=2)