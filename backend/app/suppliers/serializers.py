# backend/app/suppliers/serializers.py
from rest_framework import serializers
from .models import Supplier, SupplierProduct

class SupplierSerializer(serializers.ModelSerializer):
    class Meta:
        model = Supplier
        fields = [
            'id', 'supplier_code', 'name', 'supplier_type', 'status',
            'contact_person', 'phone', 'email', 'website', 'address',
            'postal_code', 'country', 'tax_id',
            'legal_name', 'bank_details', 'product_categories', 'specialties',
            'payment_terms', 'minimum_order_value', 'delivery_time_days',
            'return_policy',
            'total_orders', 'total_spent', 'last_order_date',
            'sales_contact', 'support_contact', 'contract_number',
            'contract_start', 'contract_end',
            'created_at', 'updated_at'
        ]
        read_only_fields = [
            'id', 'supplier_code', 'created_at', 'updated_at',
            'total_orders', 'total_spent', 'last_order_date',
        ]

class SupplierCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Supplier
        fields = [
            'name', 'supplier_type', 'contact_person', 'phone', 'email',
            'website', 'address', 'postal_code',
            'country', 'tax_id', 'legal_name', 'bank_details',
            'product_categories', 'specialties', 'payment_terms',
            'minimum_order_value', 'delivery_time_days', 'return_policy',
            'sales_contact', 'support_contact', 'contract_number',
            'contract_start', 'contract_end',
        ]

class SupplierProductSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True)
    product_code = serializers.CharField(source='product.product_code', read_only=True)
    supplier_name = serializers.CharField(source='supplier.name', read_only=True)
    
    class Meta:
        model = SupplierProduct
        fields = [
            'id', 'supplier', 'supplier_name', 'product', 'product_name',
            'product_code', 'supplier_product_code', 'unit_price',
            'min_order_quantity', 'available_quantity',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

class SupplierStatsSerializer(serializers.Serializer):
    total_suppliers = serializers.IntegerField()
    active_suppliers = serializers.IntegerField()
    by_type = serializers.DictField()
    top_suppliers = serializers.ListField(child=serializers.DictField())
    total_spent = serializers.DecimalField(max_digits=12, decimal_places=2)
    average_rating = serializers.DecimalField(max_digits=3, decimal_places=2)