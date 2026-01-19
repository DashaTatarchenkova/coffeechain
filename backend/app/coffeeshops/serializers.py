# backend/app/coffeeshops/serializers.py
from rest_framework import serializers
from .models import CoffeeShop, CoffeeShopSettings

class CoffeeShopSerializer(serializers.ModelSerializer):
    city = serializers.SerializerMethodField(read_only=True)
    manager = serializers.SerializerMethodField()
    
    def get_city(self, obj):
        if obj.region and obj.region.city:
            return {
                'id': str(obj.region.city.id),
                'name': obj.region.city.name,
                'city_code': obj.region.city.city_code
            }
        return None

    def get_manager(self, obj):
        if not obj.manager:
            return None
        return {
            "id": str(obj.manager.id),
            "full_name": f"{obj.manager.surname} {obj.manager.name} {obj.manager.patronymic or ''}".strip(),
            "employee_id": obj.manager.employee_id
        }
    
    class Meta:
        model = CoffeeShop
        fields = [
            'id', 'shop_code', 'name', 'region', 'city', 
            'address', 'phone', 'email',  'status', 
            'total_area', 'kitchen_area',  'manager',
            'monthly_target',
            'total_orders', 'total_revenue', 
            'created_at', 'opened_at', 'updated_at'
        ]
        read_only_fields = [
            'id', 'shop_code', 'created_at', 'updated_at',
            'city', 'total_orders', 'total_revenue'
        ]

class CoffeeShopCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = CoffeeShop
        fields = [
            'name', 'region', 'address', 'phone', 'email',
            'total_area', 'kitchen_area', 'manager',
            'monthly_target',  'opened_at'
        ]

class CoffeeShopSettingsSerializer(serializers.ModelSerializer):
    class Meta:
        model = CoffeeShopSettings
        fields = [
            'id', 'coffee_shop', 'tax_rate', 'service_charge',
            'rounding_policy', 'menu_version', 'special_offers',
            'seasonal_menu', 'preferred_supplier_ids', 'delivery_days',
            'min_stock_level', 'shift_duration_hours', 'breaks_enabled',
            'pos_system_version', 'receipt_template',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

class CoffeeShopStatsSerializer(serializers.Serializer):
    # Итоговые показатели
    total_shops = serializers.IntegerField(default=1)
    total_orders = serializers.IntegerField()
    total_revenue = serializers.DecimalField(max_digits=12, decimal_places=2)

    # План
    monthly_target = serializers.DecimalField(max_digits=12, decimal_places=2)
    plan_completion_percent = serializers.FloatField()

    # Сегодня
    today_orders = serializers.IntegerField()
    today_revenue = serializers.DecimalField(max_digits=12, decimal_places=2)

    # Неделя
    week_orders = serializers.IntegerField()
    week_revenue = serializers.DecimalField(max_digits=12, decimal_places=2)

    # Месяц
    month_orders = serializers.IntegerField()
    month_revenue = serializers.DecimalField(max_digits=12, decimal_places=2)

    # Средние значения
    avg_daily_revenue = serializers.DecimalField(max_digits=12, decimal_places=2)
    avg_weekly_revenue = serializers.DecimalField(max_digits=12, decimal_places=2)
    avg_monthly_revenue = serializers.DecimalField(max_digits=12, decimal_places=2)

    # Маржинальная прибыль
    marginal_profit = serializers.DecimalField(max_digits=12, decimal_places=2)
