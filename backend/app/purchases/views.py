# backend/app/purchases/views.py
from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Count, Sum, Avg
from django.utils import timezone
from datetime import timedelta

from .models import Purchase, PurchaseItem
from .serializers import (
    PurchaseSerializer, PurchaseCreateSerializer,
    PurchaseUpdateSerializer, PurchaseStatsSerializer,
    PurchaseItemSerializer
)

class PurchaseViewSet(viewsets.ModelViewSet):
    queryset = Purchase.objects.all()
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['supplier', 'status', 'purchase_type', 'payment_status', 'priority']
    search_fields = ['purchase_number', 'invoice_number', 'delivery_note', 'notes']
    ordering_fields = ['order_date', 'total_price', 'created_at', 'expected_delivery_date']
    ordering = ['-order_date']

    def get_serializer_class(self):
        if self.action == 'create':
            return PurchaseCreateSerializer
        elif self.action in ['update', 'partial_update']:
            return PurchaseUpdateSerializer
        return PurchaseSerializer

    def create(self, request, *args, **kwargs):
        """Создание закупки с позициями"""
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            purchase = serializer.save()
            purchase.order_date = timezone.now()
            purchase.requested_by = request.user.id if request.user else None
            purchase.save()
            
            # Создание позиций закупки
            items_data = request.data.get('items', [])
            for item_data in items_data:
                PurchaseItem.objects.create(purchase=purchase, **item_data)
            
            # Обновление статистики поставщика
            if purchase.supplier:
                purchase.supplier.total_orders += 1
                purchase.supplier.total_spent += purchase.total_price
                purchase.supplier.last_order_date = timezone.now().date()
                purchase.supplier.save()
            
            return Response(
                PurchaseSerializer(purchase).data,
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=True, methods=['post'])
    def update_status(self, request, pk=None):
        """Обновить статус закупки"""
        purchase = self.get_object()
        new_status = request.data.get('status')
        
        if not new_status:
            return Response(
                {'error': 'status is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        if new_status not in dict(Purchase.PurchaseStatus.choices):
            return Response(
                {'error': 'Invalid status'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        purchase.status = new_status
        
        # Установка временных меток
        now = timezone.now()
        if new_status == 'ordered':
            purchase.order_date = now
        elif new_status == 'received':
            purchase.actual_delivery_date = now.date()
            purchase.received_by = request.user.id if request.user else None
        
        purchase.save()
        return Response({'status': 'Purchase status updated'})

    @action(detail=True, methods=['post'])
    def receive_items(self, request, pk=None):
        """Принять товары по закупке"""
        purchase = self.get_object()
        
        items_data = request.data.get('items', [])
        for item_data in items_data:
            item_id = item_data.get('id')
            received_quantity = item_data.get('received_quantity')
            quality_check = item_data.get('quality_check', 'pending')
            quality_notes = item_data.get('quality_notes', '')
            batch_number = item_data.get('batch_number', '')
            expiry_date = item_data.get('expiry_date')
            
            try:
                item = PurchaseItem.objects.get(id=item_id, purchase=purchase)
                item.received_quantity = received_quantity
                item.quality_check = quality_check
                item.quality_notes = quality_notes
                item.batch_number = batch_number
                if expiry_date:
                    item.expiry_date = expiry_date
                
                # Обновить статус получения
                if received_quantity >= item.ordered_quantity:
                    item.receiving_status = 'received'
                elif received_quantity > 0:
                    item.receiving_status = 'partially_received'
                
                item.save()
                
            except PurchaseItem.DoesNotExist:
                continue
        
        # Проверить статус всей закупки
        all_received = all(
            item.receiving_status == 'received' 
            for item in purchase.items.all()
        )
        
        if all_received:
            purchase.status = 'received'
            purchase.actual_delivery_date = timezone.now().date()
            purchase.save()
        
        return Response({'status': 'Items received successfully'})

    @action(detail=True, methods=['post'])
    def process_payment(self, request, pk=None):
        """Обработать оплату закупки"""
        purchase = self.get_object()
        
        paid_amount = request.data.get('paid_amount')
        
        if not paid_amount:
            return Response(
                {'error': 'paid_amount is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            paid_amount = float(paid_amount)
        except ValueError:
            return Response(
                {'error': 'paid_amount must be a number'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        purchase.paid_amount += paid_amount
        
        if purchase.paid_amount >= purchase.total_price:
            purchase.payment_status = 'paid'
        elif purchase.paid_amount > 0:
            purchase.payment_status = 'partially_paid'
        
        purchase.save()
        
        return Response({
            'status': 'Payment processed successfully',
            'new_paid_amount': purchase.paid_amount,
            'payment_status': purchase.payment_status
        })

    @action(detail=False, methods=['get'])
    def stats(self, request):
        """Статистика по закупкам"""
        today = timezone.now().date()
        month_ago = today - timedelta(days=30)
        
        stats = {
            'total_purchases': Purchase.objects.count(),
            'pending_purchases': Purchase.objects.filter(status='ordered').count(),
            'total_spent': Purchase.objects.aggregate(total=Sum('total_price'))['total'] or 0,
            'average_purchase_value': Purchase.objects.aggregate(avg=Avg('total_price'))['avg'] or 0,
            'by_status': dict(Purchase.objects.values('status').annotate(count=Count('id'))),
            'by_supplier': dict(Purchase.objects.values('supplier__name').annotate(count=Count('id'))),
            'monthly_spending': Purchase.objects.filter(
                order_date__date__gte=month_ago
            ).aggregate(total=Sum('total_price'))['total'] or 0
        }
        
        serializer = PurchaseStatsSerializer(stats)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def pending(self, request):
        """Ожидающие закупки"""
        pending_purchases = Purchase.objects.filter(status__in=['ordered', 'partially_received'])
        serializer = self.get_serializer(pending_purchases, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['get'])
    def items(self, request, pk=None):
        """Получить позиции закупки"""
        purchase = self.get_object()
        items = purchase.items.all()
        serializer = PurchaseItemSerializer(items, many=True)
        return Response(serializer.data)

class PurchaseItemViewSet(viewsets.ModelViewSet):
    queryset = PurchaseItem.objects.all()
    serializer_class = PurchaseItemSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        queryset = super().get_queryset()
        
        # Фильтрация по закупке
        purchase_id = self.request.query_params.get('purchase_id')
        if purchase_id:
            queryset = queryset.filter(purchase_id=purchase_id)
        
        # Фильтрация по продукту
        product_id = self.request.query_params.get('product_id')
        if product_id:
            queryset = queryset.filter(product_id=product_id)
        
        return queryset