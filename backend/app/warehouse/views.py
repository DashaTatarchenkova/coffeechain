# backend/app/warehouse/views.py
from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Count, Sum, Avg
from django.utils import timezone
from datetime import timedelta

from .models import Warehouse, Stock, StockMovement
from .serializers import (
    WarehouseSerializer, StockSerializer,
    StockMovementSerializer, WarehouseStatsSerializer
)

class WarehouseViewSet(viewsets.ModelViewSet):
    queryset = Warehouse.objects.filter(is_active=True)
    serializer_class = WarehouseSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['warehouse_type', 'is_active']
    search_fields = ['name', 'warehouse_code', 'address']
    ordering_fields = ['name', 'created_at', 'total_area']
    ordering = ['warehouse_type', 'name']

    @action(detail=True, methods=['get'])
    def stock(self, request, pk=None):
        """Запасы на складе"""
        warehouse = self.get_object()
        stock_items = warehouse.stock_items.all()
        serializer = StockSerializer(stock_items, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['get'])
    def movements(self, request, pk=None):
        """Движения на складе"""
        warehouse = self.get_object()
        
        # Получить все движения связанные со складом
        movements = StockMovement.objects.filter(
            from_warehouse=warehouse
        ) | StockMovement.objects.filter(
            to_warehouse=warehouse
        )
        
        movements = movements.order_by('-movement_date')
        serializer = StockMovementSerializer(movements, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['get'])
    def stats(self, request, pk=None):
        """Статистика по складу"""
        warehouse = self.get_object()
        
        stats = {
            'total_items': warehouse.stock_items.count(),
            'total_value': warehouse.stock_items.aggregate(total=Sum('total_value'))['total'] or 0,
            'available_items': warehouse.stock_items.aggregate(total=Sum('quantity_available'))['total'] or 0,
            'reserved_items': warehouse.stock_items.aggregate(total=Sum('quantity_reserved'))['total'] or 0,
            'low_stock_items': warehouse.stock_items.filter(status='low_stock').count(),
            'out_of_stock_items': warehouse.stock_items.filter(status='out_of_stock').count(),
            'recent_movements': warehouse.stock_items.filter(
                last_received_date__gte=timezone.now() - timedelta(days=7)
            ).count()
        }
        
        return Response(stats)

    @action(detail=False, methods=['get'])
    def summary(self, request):
        """Сводная информация по всем складам"""
        stats = {
            'total_warehouses': Warehouse.objects.count(),
            'active_warehouses': Warehouse.objects.filter(is_active=True).count(),
            'total_capacity': Warehouse.objects.aggregate(total=Sum('capacity'))['total'] or 0,
            'total_inventory_value': Stock.objects.aggregate(total=Sum('total_value'))['total'] or 0,
            'by_type': dict(Warehouse.objects.values('warehouse_type').annotate(count=Count('id')))
        }
        
        serializer = WarehouseStatsSerializer(stats)
        return Response(serializer.data)

class StockViewSet(viewsets.ModelViewSet):
    queryset = Stock.objects.filter(is_active=True)
    serializer_class = StockSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['warehouse', 'product', 'status', 'is_active']
    search_fields = ['product__name', 'stock_id', 'batch_number']
    ordering_fields = ['quantity_available', 'total_value', 'expiry_date', 'created_at']
    ordering = ['product__name']

    @action(detail=True, methods=['post'])
    def adjust(self, request, pk=None):
        """Корректировка запаса"""
        stock = self.get_object()
        
        adjustment_type = request.data.get('type')  # 'add' или 'remove'
        quantity = request.data.get('quantity')
        reason = request.data.get('reason', 'Manual adjustment')
        
        if not adjustment_type or not quantity:
            return Response(
                {'error': 'type and quantity are required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            quantity = float(quantity)
        except ValueError:
            return Response(
                {'error': 'quantity must be a number'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Создать движение запасов
        movement = StockMovement.objects.create(
            movement_type='adjustment',
            product=stock.product,
            from_warehouse=stock.warehouse if adjustment_type == 'remove' else None,
            to_warehouse=stock.warehouse if adjustment_type == 'add' else None,
            quantity=quantity,
            unit=stock.product_unit,
            unit_cost=stock.unit_cost,
            reason=reason,
            performed_by=request.user.id if request.user else None
        )
        
        # Обновить запас
        if adjustment_type == 'add':
            stock.quantity_available += quantity
        elif adjustment_type == 'remove':
            if stock.quantity_available < quantity:
                return Response(
                    {'error': 'Not enough stock available'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            stock.quantity_available -= quantity
        
        stock.save()
        
        return Response({
            'status': 'Stock adjusted successfully',
            'new_quantity': stock.quantity_available,
            'movement_id': movement.id
        })

    @action(detail=False, methods=['get'])
    def low_stock(self, request):
        """Запасы с низким уровнем"""
        low_stock = self.queryset.filter(status='low_stock')
        serializer = self.get_serializer(low_stock, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def expiring_soon(self, request):
        """Запасы с истекающим сроком годности"""
        soon = timezone.now().date() + timedelta(days=30)
        expiring = self.queryset.filter(
            expiry_date__isnull=False,
            expiry_date__lte=soon,
            expiry_date__gte=timezone.now().date()
        )
        serializer = self.get_serializer(expiring, many=True)
        return Response(serializer.data)

class StockMovementViewSet(viewsets.ModelViewSet):
    queryset = StockMovement.objects.all()
    serializer_class = StockMovementSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['movement_type', 'product', 'from_warehouse', 'to_warehouse']
    ordering_fields = ['movement_date', 'created_at']
    ordering = ['-movement_date']
    
    def get_queryset(self):
        queryset = super().get_queryset()
        
        # Фильтрация по дате
        start_date = self.request.query_params.get('start_date')
        end_date = self.request.query_params.get('end_date')
        if start_date:
            queryset = queryset.filter(movement_date__date__gte=start_date)
        if end_date:
            queryset = queryset.filter(movement_date__date__lte=end_date)
        
        return queryset

    @action(detail=False, methods=['get'])
    def recent(self, request):
        """Недавние движения"""
        recent_movements = self.queryset.filter(
            movement_date__gte=timezone.now() - timedelta(days=7)
        )
        serializer = self.get_serializer(recent_movements, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['post'])
    def transfer(self, request):
        """Перемещение запасов между складами"""
        from_warehouse_id = request.data.get('from_warehouse_id')
        to_warehouse_id = request.data.get('to_warehouse_id')
        product_id = request.data.get('product_id')
        quantity = request.data.get('quantity')
        
        if not all([from_warehouse_id, to_warehouse_id, product_id, quantity]):
            return Response(
                {'error': 'All fields are required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            # Получить исходный запас
            from_stock = Stock.objects.get(
                warehouse_id=from_warehouse_id,
                product_id=product_id
            )
            
            if from_stock.quantity_available < float(quantity):
                return Response(
                    {'error': 'Not enough stock available'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            # Создать движение
            movement = StockMovement.objects.create(
                movement_type='transfer',
                product_id=product_id,
                from_warehouse_id=from_warehouse_id,
                to_warehouse_id=to_warehouse_id,
                quantity=quantity,
                unit=from_stock.product_unit,
                unit_cost=from_stock.unit_cost,
                performed_by=request.user.id if request.user else None
            )
            
            # Обновить исходный запас
            from_stock.quantity_available -= float(quantity)
            from_stock.save()
            
            # Получить или создать целевой запас
            to_stock, created = Stock.objects.get_or_create(
                warehouse_id=to_warehouse_id,
                product_id=product_id,
                defaults={
                    'product_unit': from_stock.product_unit,
                    'unit_cost': from_stock.unit_cost,
                    'quantity_available': float(quantity)
                }
            )
            
            if not created:
                to_stock.quantity_available += float(quantity)
                to_stock.save()
            
            return Response({
                'status': 'Transfer completed successfully',
                'movement_id': movement.id
            })
            
        except Stock.DoesNotExist:
            return Response(
                {'error': 'Source stock not found'},
                status=status.HTTP_404_NOT_FOUND
            )