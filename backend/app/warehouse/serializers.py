# backend/app/warehouse/serializers.py
from rest_framework import serializers
from .models import Warehouse, Stock, StockMovement

class WarehouseSerializer(serializers.ModelSerializer):
    region_name = serializers.CharField(source='region.name', read_only=True, allow_null=True)
    coffee_shop_name = serializers.CharField(source='coffee_shop.name', read_only=True, allow_null=True)
    
    class Meta:
        model = Warehouse
        fields = [
            'id', 'warehouse_code', 'name', 'warehouse_type',
            'region', 'region_name', 'coffee_shop',
            'coffee_shop_name', 'address', 'contact_person',
            'contact_phone', 'total_area', 'capacity',
            'temperature_min', 'temperature_max', 'humidity_min',
            'humidity_max', 'manager_id', 'is_active',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'warehouse_code', 'created_at', 'updated_at']

class StockSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True)
    product_code = serializers.CharField(source='product.product_code', read_only=True)
    warehouse_name = serializers.CharField(source='warehouse.name', read_only=True)
    
    class Meta:
        model = Stock
        fields = [
            'id', 'stock_id', 'product', 'product_name', 'product_code',
            'product_unit', 'warehouse', 'warehouse_name', 'location_code',
            'quantity_available', 'quantity_reserved', 'quantity_on_hand',
            'status', 'is_active', 'min_level', 'reorder_level', 'max_level',
            'batch_number', 'expiry_date', 'manufactured_date', 'unit_cost',
            'total_value', 'last_received_date', 'last_issued_date',
            'created_at', 'updated_at', 'last_counted'
        ]
        read_only_fields = [
            'id', 'stock_id', 'created_at', 'updated_at',
            'total_value', 'status'
        ]

class StockMovementSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True)
    from_warehouse_name = serializers.CharField(source='from_warehouse.name', read_only=True, allow_null=True)
    to_warehouse_name = serializers.CharField(source='to_warehouse.name', read_only=True, allow_null=True)
    
    class Meta:
        model = StockMovement
        fields = [
            'id', 'movement_number', 'movement_type', 'reference_type',
            'reference_id', 'reference_number', 'product', 'product_name',
            'from_warehouse', 'from_warehouse_name', 'to_warehouse',
            'to_warehouse_name', 'coffee_shop_id', 'quantity', 'unit',
            'unit_cost', 'total_value', 'batch_number', 'expiry_date',
            'performed_by', 'authorized_by', 'notes', 'reason',
            'movement_date', 'created_at'
        ]
        read_only_fields = [
            'id', 'movement_number', 'created_at', 'movement_date',
            'total_value'
        ]

class WarehouseStatsSerializer(serializers.Serializer):
    total_warehouses = serializers.IntegerField()
    active_warehouses = serializers.IntegerField()
    total_capacity = serializers.DecimalField(max_digits=12, decimal_places=3)
    total_inventory_value = serializers.DecimalField(max_digits=12, decimal_places=2)
    by_type = serializers.DictField()