# backend/app/products/serializers.py
from rest_framework import serializers
from .models import Product, ProductCategory, ProductPriceHistory

class ProductCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductCategory
        fields = [
            'id', 'category_code', 'name', 'parent_category',
            'description', 'product_type', 'unit_of_measure',
            'is_perishable', 'shelf_life_days', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

class ProductSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    
    class Meta:
        model = Product
        fields = [
            'id', 'product_code', 'name', 'category', 'category_name',
            'description', 'specifications', 'barcode', 'sku', 'amount',
            'unit', 'purchase_price', 'average_cost', 'last_purchase_price',
            'min_stock_level', 'reorder_point', 'max_stock_level',
            'lead_time_days', 'is_perishable', 'shelf_life_days',
            'requires_refrigeration', 'status', 'is_active',
            'preferred_supplier_id', 'alternative_supplier_ids',
            'weight', 'volume', 'dimensions', 'storage_conditions',
            'storage_location', 'used_in_recipes', 'monthly_consumption',
            'created_at', 'updated_at'
        ]
        read_only_fields = [
            'id', 'product_code', 'created_at', 'updated_at',
            'average_cost', 'last_purchase_price', 'used_in_recipes'
            'monthly_consumption'
        ]

class ProductCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = [
            'name', 'category', 'description', 'specifications', 'barcode',
            'sku', 'amount', 'unit', 'purchase_price', 'min_stock_level',
            'reorder_point', 'max_stock_level', 'lead_time_days', 'status',
            'is_perishable', 'shelf_life_days', 'requires_refrigeration',
            'preferred_supplier_id', 'alternative_supplier_ids',
            'weight', 'volume', 'dimensions', 'storage_conditions',
            'storage_location'
        ]

class ProductPriceHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductPriceHistory
        fields = ['id', 'product', 'purchase_price', 'effective_date', 'supplier_id', 'created_at']
        read_only_fields = ['id', 'created_at']

class ProductStatsSerializer(serializers.Serializer):
    total_products = serializers.IntegerField()
    active_products = serializers.IntegerField()
    low_stock = serializers.IntegerField()
    out_of_stock = serializers.IntegerField()
    by_category = serializers.DictField()
    total_inventory_value = serializers.DecimalField(max_digits=12, decimal_places=2)
    average_price = serializers.DecimalField(max_digits=10, decimal_places=2)