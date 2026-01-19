# backend/app/staff/serializers.py
from rest_framework import serializers
from .models import Staff, StaffSchedule

class StaffSerializer(serializers.ModelSerializer):
    coffee_shop_name = serializers.CharField(source='coffee_shop.name', read_only=True)
    coffee_shop_code = serializers.CharField(source='coffee_shop.shop_code', read_only=True)
    region_name = serializers.SerializerMethodField()
    city_name = serializers.SerializerMethodField()
    
    class Meta:
        model = Staff
        fields = [
            'id', 'employee_id', 'name', 'surname', 'patronymic',
            'network_role', 'shift', 'coffee_shop', 'coffee_shop_name',
            'coffee_shop_code', 'region_name', 'city_name', 'personal_phone',
            'work_phone', 'email',
            'hire_date', 'employment_type', 'salary', 'hourly_rate',
            'status', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'employee_id', 'created_at', 'updated_at']

    def get_region_name(self, obj):
        return obj.coffee_shop.region.name if obj.coffee_shop and obj.coffee_shop.region else None

    def get_city_name(self, obj):
        return obj.coffee_shop.region.city.name if obj.coffee_shop and obj.coffee_shop.region and obj.coffee_shop.region.city else None

class StaffCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Staff
        fields = [
            'name', 'surname', 'patronymic', 'network_role', 'shift',
            'coffee_shop', 'personal_phone', 'work_phone',
            'email', 'hire_date',
            'employment_type', 'salary', 'hourly_rate'
        ]

class StaffScheduleSerializer(serializers.ModelSerializer):
    staff_name = serializers.CharField(source='staff.name', read_only=True)
    
    class Meta:
        model = StaffSchedule
        fields = [
            'id', 'staff', 'staff_name', 'week_start', 'schedule',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

class StaffStatsSerializer(serializers.Serializer):
    total_staff = serializers.IntegerField()
    active_staff = serializers.IntegerField()
    by_role = serializers.DictField()
    by_shop = serializers.DictField()
    average_salary = serializers.DecimalField(max_digits=10, decimal_places=2)