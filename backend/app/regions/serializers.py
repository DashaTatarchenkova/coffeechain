# backend/app/regions/serializers.py
from rest_framework import serializers
from .models import Region

class RegionSerializer(serializers.ModelSerializer):
    city_name = serializers.CharField(source='city.name', read_only=True)
    city_code = serializers.CharField(source='city.city_code', read_only=True)
    
    class Meta:
        model = Region
        fields = [
            'id', 'region_code', 'name', 'city', 'city_name', 'city_code',
            'region_type', 'area_manager_id', 'total_shops',
            'average_income', 'delivery_hub_id', 'delivery_schedule',
            'is_active', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at', 'total_shops']

class RegionCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Region
        fields = [
            'region_code', 'name', 'city', 'region_type', 'area_manager_id',
            'average_income', 'delivery_hub_id',
            'delivery_schedule'
        ]

class RegionWithStatsSerializer(RegionSerializer):
    shops_count = serializers.IntegerField(read_only=True)
    active_shops = serializers.IntegerField(read_only=True)
    monthly_revenue = serializers.DecimalField(max_digits=12, decimal_places=2, read_only=True)