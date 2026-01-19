# backend/app/products/views.py
from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Count, Sum, Avg, Q, F, Case, When, Value, CharField
from django.db import transaction
from decimal import Decimal

from .models import Product, ProductCategory, ProductPriceHistory
from .serializers import (
    ProductSerializer, ProductCreateSerializer, ProductStatsSerializer,
    ProductCategorySerializer, ProductPriceHistorySerializer
)

class ProductCategoryViewSet(viewsets.ModelViewSet):
    queryset = ProductCategory.objects.all()
    serializer_class = ProductCategorySerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'category_code', 'description']
    ordering_fields = ['name', 'created_at']
    ordering = ['name']

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.filter(is_active=True)
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['category__name', 'status', 'is_active', 'is_perishable', 'requires_refrigeration']
    search_fields = ['name', 'product_code', 'barcode', 'sku', 'description']
    ordering_fields = ['name', 'amount', 'purchase_price', 'created_at']
    ordering = ['category__name', 'name']

    def get_serializer_class(self):
        if self.action == 'create':
            return ProductCreateSerializer
        return ProductSerializer

    @action(detail=True, methods=['get'])
    def price_history(self, request, pk=None):
        """История цен продукта"""
        product = self.get_object()
        history = product.price_history.all().order_by('-effective_date')
        serializer = ProductPriceHistorySerializer(history, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def update_price(self, request, pk=None):
        """Обновить цену продукта"""
        product = self.get_object()
        
        new_price = request.data.get('purchase_price')
        supplier_id = request.data.get('supplier_id')
        
        if not new_price:
            return Response(
                {'error': 'purchase_price is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            new_price = float(new_price)
        except ValueError:
            return Response(
                {'error': 'purchase_price must be a number'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Сохранить старую цену в историю
        ProductPriceHistory.objects.create(
            product=product,
            purchase_price=product.purchase_price,
            effective_date=product.updated_at.date() if product.updated_at else None,
            supplier_id=product.preferred_supplier_id
        )
        
        # Обновить цену
        product.purchase_price = new_price
        product.last_purchase_price = new_price
        
        # Обновить среднюю стоимость
        if product.average_cost == 0:
            product.average_cost = new_price
        else:
            product.average_cost = (product.average_cost + new_price) / 2
        
        product.save()
        
        return Response({'status': 'Price updated successfully'})

    @action(detail=False, methods=['get'], url_path='update_stock')
    def refresh_stock_statuses(self, request):
        """
        Массово пересчитывает статусы продуктов
        НЕ меняет amount
        """

        updated = Product.objects.update(
            status=Case(
                When(amount__lte=0, then=Value(Product.ProductStatus.OUT_OF_STOCK)),
                When(amount__lte=F('min_stock_level'), then=Value(Product.ProductStatus.OUT_OF_STOCK)),
                When(amount__lte=F('reorder_point'), then=Value(Product.ProductStatus.NEAR_OF_STOCK)),
                default=Value(Product.ProductStatus.ACTIVE),
                output_field=CharField()
            )
        )

        return Response({
            'status': 'ok',
            'updated_products': updated
        })

    @action(detail=True, methods=['post'])
    def update_stock(self, request, pk=None):
        """
        Обновление складских остатков продукта.

        Используется для:
        - прихода товара (add)
        - ручного списания (remove)
        - инвентаризации / корректировки (set)

        НЕ используется для списаний по заказам.
        """
        product = self.get_object()

        action_type = request.data.get('action')  # add | remove | set
        amount = request.data.get('amount')

        if action_type not in ('add', 'remove', 'set') or amount is None:
            return Response(
                {'error': 'action (add/remove/set) and amount are required'},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            amount = Decimal(str(amount))
        except Exception:
            return Response(
                {'error': 'amount must be a valid number'},
                status=status.HTTP_400_BAD_REQUEST
            )

        if amount < 0:
            return Response(
                {'error': 'amount must be >= 0'},
                status=status.HTTP_400_BAD_REQUEST
            )

        with transaction.atomic():
            # Блокируем строку продукта на время изменения
            product = Product.objects.select_for_update().get(pk=product.pk)

            if action_type == 'add':
                product.amount += amount

            elif action_type == 'remove':
                if product.amount < amount:
                    return Response(
                        {'error': 'Not enough stock available'},
                        status=status.HTTP_400_BAD_REQUEST
                    )
                product.amount -= amount

            elif action_type == 'set':
                product.amount = amount

            # Обновляем статус централизованно
            product.status = product.calculate_status()
            product.save(update_fields=['amount', 'status'])

        return Response(
            {
                'status': 'ok',
                'action': action_type,
                'amount': product.amount,
                'product_status': product.status
            },
            status=status.HTTP_200_OK
        )

    @action(detail=False, methods=['get'])
    def stats(self, request):
        """Статистика по продуктам"""
        stats = {
            'total_products': Product.objects.count(),
            'active_products': Product.objects.filter(is_active=True).count(),
            'low_stock': Product.objects.filter(
                Q(amount__lte=F('min_stock_level')) & 
                Q(amount__gt=0)
            ).count(),
            'out_of_stock': Product.objects.filter(amount__lte=0).count(),
            'by_category': dict(Product.objects.values('category__name').annotate(count=Count('id'))),
            'total_inventory_value': Product.objects.aggregate(
                total=Sum(F('amount') * F('average_cost'))
            )['total'] or 0,
            'average_price': Product.objects.aggregate(avg=Avg('purchase_price'))['avg'] or 0
        }
        
        serializer = ProductStatsSerializer(stats)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def low_stock(self, request):
        """Продукты с низким запасом"""
        low_stock_products = Product.objects.filter(
            Q(amount__lte=models.F('min_stock_level')) & 
            Q(amount__gt=0) &
            Q(is_active=True)
        )
        serializer = self.get_serializer(low_stock_products, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def out_of_stock(self, request):
        """Продукты отсутствующие на складе"""
        out_of_stock_products = Product.objects.filter(
            amount__lte=0,
            is_active=True
        )
        serializer = self.get_serializer(out_of_stock_products, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def activate(self, request, pk=None):
        """Активировать продукт"""
        product = self.get_object()
        product.is_active = True
        product.status = 'active'
        product.save()
        return Response({'status': 'Product activated'})

    @action(detail=True, methods=['post'])
    def deactivate(self, request, pk=None):
        """Деактивировать продукт"""
        product = self.get_object()
        product.is_active = False
        product.status = 'out_of_stock'
        product.save()
        return Response({'status': 'Product deactivated'})

class ProductPriceHistoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = ProductPriceHistory.objects.all()
    serializer_class = ProductPriceHistorySerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        queryset = super().get_queryset()
        
        # Фильтрация по продукту
        product_id = self.request.query_params.get('product_id')
        if product_id:
            queryset = queryset.filter(product_id=product_id)
        
        return queryset