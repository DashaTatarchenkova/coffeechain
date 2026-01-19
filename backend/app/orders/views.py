# backend/app/orders/views.py
from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Count, Sum, Avg
from django.utils import timezone
from datetime import timedelta
import uuid

from .models import Order, OrderItem
from .serializers import (
    OrderSerializer, OrderCreateSerializer,
    OrderUpdateSerializer, OrderStatsSerializer,
    OrderItemSerializer
)

class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['coffee_shop', 'status', 'payment_status', 'order_type', 'source']
    search_fields = ['order_number', 'client__name', 'customer_notes']
    ordering_fields = ['order_date', 'total_amount', 'created_at']
    ordering = ['-order_date']

    def get_serializer_class(self):
        if self.action == 'create':
            return OrderCreateSerializer
        elif self.action in ['update', 'partial_update']:
            return OrderUpdateSerializer
        return OrderSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        
        # Фильтрация по кофейне
        coffee_shop_id = self.request.query_params.get('coffee_shop_id')
        if coffee_shop_id:
            queryset = queryset.filter(coffee_shop_id=coffee_shop_id)
        
        # Фильтрация по клиенту
        client_id = self.request.query_params.get('client_id')
        if client_id:
            queryset = queryset.filter(client_id=client_id)
        
        # Фильтрация по дате
        start_date = self.request.query_params.get('start_date')
        end_date = self.request.query_params.get('end_date')
        if start_date:
            queryset = queryset.filter(order_date__date__gte=start_date)
        if end_date:
            queryset = queryset.filter(order_date__date__lte=end_date)
        
        # Фильтрация по статусу
        status_filter = self.request.query_params.get('status')
        if status_filter:
            queryset = queryset.filter(status=status_filter)
        
        return queryset

    def create(self, request, *args, **kwargs):
        """Создание заказа с позициями"""
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            order = serializer.save()
            
            # Создание позиций заказа
            items_data = request.data.get('items', [])
            for item_data in items_data:
                OrderItem.objects.create(order=order, **item_data)
            
            # Обновление клиента
            if order.client:
                order.client.total_orders += 1
                order.client.total_spent += order.total_amount
                order.client.last_order_date = timezone.now()
                order.client.average_order_value = (
                    order.client.total_spent / order.client.total_orders
                )
                order.client.save()
            
            # Обновление кофейни
            order.coffee_shop.total_orders += 1
            order.coffee_shop.total_revenue += order.total_amount
            order.coffee_shop.save()
            
            return Response(
                OrderSerializer(order).data,
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=True, methods=['post'])
    def update_status(self, request, pk=None):
        """Обновить статус заказа"""
        order = self.get_object()
        new_status = request.data.get('status')
        
        if not new_status:
            return Response(
                {'error': 'status is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        if new_status not in dict(Order.Status.choices):
            return Response(
                {'error': 'Invalid status'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        order.status = new_status
        
        # Установка временных меток
        now = timezone.now()
        if new_status == 'confirmed':
            order.confirmed_at = now
        elif new_status == 'preparing':
            order.preparing_at = now
        elif new_status == 'ready':
            order.ready_at = now
        elif new_status == 'completed':
            order.completed_at = now
        elif new_status == 'cancelled':
            order.cancelled_at = now
        
        order.save()
        return Response({'status': 'Order status updated'})

    @action(detail=True, methods=['post'])
    def process_payment(self, request, pk=None):
        """Обработать оплату заказа"""
        order = self.get_object()
        
        payment_method = request.data.get('payment_method')
        payment_reference = request.data.get('payment_reference')
        
        if not payment_method:
            return Response(
                {'error': 'payment_method is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        order.payment_status = True
        order.payment_method = payment_method
        order.payment_reference = payment_reference
        order.paid_at = timezone.now()
        order.save()
        
        return Response({'status': 'Payment processed successfully'})

    @action(detail=False, methods=['get'])
    def stats(self, request):
        """Статистика по заказам"""
        today = timezone.now().date()
        week_ago = today - timedelta(days=7)
        month_ago = today - timedelta(days=30)
        
        stats = {
            'today_orders': Order.objects.filter(order_date__date=today).count(),
            'today_revenue': Order.objects.filter(
                order_date__date=today, payment_status=True
            ).aggregate(total=Sum('total_amount'))['total'] or 0,
            'week_orders': Order.objects.filter(order_date__date__gte=week_ago).count(),
            'week_revenue': Order.objects.filter(
                order_date__date__gte=week_ago, payment_status=True
            ).aggregate(total=Sum('total_amount'))['total'] or 0,
            'month_orders': Order.objects.filter(order_date__date__gte=month_ago).count(),
            'month_revenue': Order.objects.filter(
                order_date__date__gte=month_ago, payment_status=True
            ).aggregate(total=Sum('total_amount'))['total'] or 0,
            'by_status': dict(Order.objects.values('status').annotate(count=Count('id'))),
            'by_type': dict(Order.objects.values('order_type').annotate(count=Count('id'))),
            'average_order_value': Order.objects.filter(
                payment_status=True
            ).aggregate(avg=Avg('total_amount'))['avg'] or 0
        }
        
        serializer = OrderStatsSerializer(stats)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def by_coffee_shop(self, request):
        """Заказы по кофейне"""
        coffee_shop_id = request.query_params.get('coffee_shop_id')
        if not coffee_shop_id:
            return Response(
                {'error': 'coffee_shop_id parameter is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        orders = self.queryset.filter(coffee_shop_id=coffee_shop_id)
        serializer = self.get_serializer(orders, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['get'])
    def items(self, request, pk=None):
        """Получить позиции заказа"""
        order = self.get_object()
        items = order.items.all()
        serializer = OrderItemSerializer(items, many=True)
        return Response(serializer.data)

class OrderItemViewSet(viewsets.ModelViewSet):
    queryset = OrderItem.objects.all()
    serializer_class = OrderItemSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        queryset = super().get_queryset()
        
        # Фильтрация по заказу
        order_id = self.request.query_params.get('order_id')
        if order_id:
            queryset = queryset.filter(order_id=order_id)
        
        # Фильтрация по рецепту
        recipe_id = self.request.query_params.get('recipe_id')
        if recipe_id:
            queryset = queryset.filter(recipe_id=recipe_id)
        
        return queryset