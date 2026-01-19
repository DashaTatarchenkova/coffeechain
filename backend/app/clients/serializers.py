# backend/app/clients/serializers.py
from rest_framework import serializers
from .models import Client

class ClientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Client
        fields = [
            'id', 'client_id', 'name', 'phone', 'email', 'user_id',
            'total_orders', 'total_spent', 'average_order_value', 
            'status', 'created_at', 'updated_at'
        ]
        read_only_fields = [
            'id', 'client_id', 'created_at', 'updated_at', 'user_id',
            'total_orders', 'total_spent', 'average_order_value'
        ]

class ClientCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Client
        fields = [
            'name', 'phone', 'email',
            'status'
        ]
        extra_kwargs = {
            'status': {'required': False, 'default': 'is_active'},
        }

class ClientStatsSerializer(serializers.Serializer):
    total_clients = serializers.IntegerField()
    active_clients = serializers.IntegerField()
    new_clients_today = serializers.IntegerField()
    average_order_value = serializers.DecimalField(max_digits=8, decimal_places=2)
    total_revenue = serializers.DecimalField(max_digits=12, decimal_places=2)