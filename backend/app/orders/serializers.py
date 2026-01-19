# backend/app/orders/serializers.py
from rest_framework import serializers
from .models import Order, OrderItem

class OrderItemSerializer(serializers.ModelSerializer):
    # recipe_name = serializers.CharField(source='recipe.name', read_only=True, allow_null=True)
    recipe_name = serializers.SerializerMethodField()

    class Meta:
        model = OrderItem
        fields = [
            'id', 'order', 'recipe', 'recipe_name', 'recipe_category',
            'quantity', 'unit_price', 'customizations',
            'item_subtotal', 'item_discount', 'item_total',
            'preparation_status', 'prepared_by', 'prepared_at',
            'created_at', 'updated_at'
        ]
        read_only_fields = [
            'id', 'item_subtotal', 'item_total', 'created_at', 'updated_at'
        ]

    def get_recipe_name(self, obj):
    # Если рецепт есть — берём его название
        if obj.recipe:
            return obj.recipe.recipe_name
        # Иначе fallback на кэшированное имя
        return obj.recipe_name

class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    coffee_shop_name = serializers.CharField(source='coffee_shop.name', read_only=True)
    coffee_shop_code = serializers.CharField(source='coffee_shop.shop_code', read_only=True)
    client_name = serializers.CharField(source='client.name', read_only=True, allow_null=True)
    
    class Meta:
        model = Order
        fields = [
            'id', 'order_number', 'client', 'client_name', 'coffee_shop',
            'coffee_shop_name', 'coffee_shop_code', 'order_type', 'status',
            'order_date', 'confirmed_at', 'preparing_at', 'ready_at',
            'completed_at', 'cancelled_at', 'payment_status', 'payment_method',
            'payment_reference', 'paid_at', 'subtotal', 'tax_amount',
            'service_charge', 'discount_amount', 'total_amount',
            'cashier_id', 'barista_id', 'source', 'items', 
            'created_at', 'updated_at'
        ]
        read_only_fields = [
            'id', 'order_number', 'created_at', 'updated_at',
            'total_amount', 'subtotal'
        ]

class OrderCreateSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, write_only=True, required=False)
    
    class Meta:
        model = Order
        fields = [
            'client', 'coffee_shop', 'order_type', 'payment_method',
            'items'
        ]

class OrderUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = ['status', 'payment_status', 'payment_method']

class OrderStatsSerializer(serializers.Serializer):
    today_orders = serializers.IntegerField()
    today_revenue = serializers.DecimalField(max_digits=12, decimal_places=2)
    week_orders = serializers.IntegerField()
    week_revenue = serializers.DecimalField(max_digits=12, decimal_places=2)
    month_orders = serializers.IntegerField()
    month_revenue = serializers.DecimalField(max_digits=12, decimal_places=2)
    by_status = serializers.DictField()
    by_type = serializers.DictField()
    average_order_value = serializers.DecimalField(max_digits=8, decimal_places=2)