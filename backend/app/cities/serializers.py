# backend/app/cities/serializers.py
from rest_framework import serializers
from .models import City

class CitySerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = [
            'id', 'city_code', 'name', 'country', 'timezone', 'currency',
            'is_active', 'regional_manager_id',
            'regional_office_address', 'regional_phone',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

class CityCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = [
            'city_code', 'name', 'country', 'timezone', 'currency', 'is_active',
            'regional_manager_id', 'regional_office_address',
            'regional_phone'
        ]

class CityStatsSerializer(serializers.Serializer):
    total_shops = serializers.IntegerField()
    total_regions = serializers.IntegerField()
    total_revenue = serializers.DecimalField(max_digits=12, decimal_places=2)
    average_order_value = serializers.DecimalField(max_digits=8, decimal_places=2)