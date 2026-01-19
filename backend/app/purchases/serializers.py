# backend/app/purchases/serializers.py
from rest_framework import serializers
from .models import Purchase, PurchaseItem

class PurchaseItemSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True, allow_null=True)
    
    class Meta:
        model = PurchaseItem
        fields = [
            'id', 'purchase', 'product', 'product_name', 'product_unit',
            'ordered_quantity', 'received_quantity', 'unit', 'unit_price',
            'discount_percentage', 'item_subtotal', 'item_tax', 'item_total',
            'receiving_status', 'quality_check', 'quality_notes',
            'batch_number', 'expiry_date', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'item_subtotal', 'item_total', 'created_at', 'updated_at']

class PurchaseSerializer(serializers.ModelSerializer):
    items = PurchaseItemSerializer(many=True, read_only=True)
    supplier_name = serializers.CharField(source='supplier.name', read_only=True, allow_null=True)
    
    class Meta:
        model = Purchase
        fields = [
            'id', 'purchase_number', 'supplier', 'supplier_name',
            'destination_shop_id', 'destination_warehouse_id',
            'purchase_type', 'status', 'priority', 'order_date',
            'expected_delivery_date', 'actual_delivery_date',
            'subtotal', 'tax_amount', 'shipping_cost', 'discount_amount',
            'total_price', 'payment_terms', 'payment_due_date',
            'payment_status', 'paid_amount', 'invoice_number',
            'delivery_note', 'requested_by', 'approved_by', 'received_by',
            'notes', 'rejection_reason', 'items', 'created_at', 'updated_at'
        ]
        read_only_fields = [
            'id', 'purchase_number', 'created_at', 'updated_at',
            'subtotal', 'tax_amount', 'total_price'
        ]

class PurchaseCreateSerializer(serializers.ModelSerializer):
    items = PurchaseItemSerializer(many=True, write_only=True)
    
    class Meta:
        model = Purchase
        fields = [
            'supplier', 'destination_shop_id', 'destination_warehouse_id',
            'purchase_type', 'priority', 'expected_delivery_date',
            'payment_terms', 'notes', 'items'
        ]

class PurchaseUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Purchase
        fields = ['status', 'payment_status', 'actual_delivery_date', 'notes']

class PurchaseStatsSerializer(serializers.Serializer):
    total_purchases = serializers.IntegerField()
    pending_purchases = serializers.IntegerField()
    total_spent = serializers.DecimalField(max_digits=12, decimal_places=2)
    average_purchase_value = serializers.DecimalField(max_digits=10, decimal_places=2)
    by_status = serializers.DictField()
    by_supplier = serializers.DictField()
    monthly_spending = serializers.DecimalField(max_digits=12, decimal_places=2)