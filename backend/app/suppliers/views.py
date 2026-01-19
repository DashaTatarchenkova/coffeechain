# backend/app/suppliers/views.py
from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Count, Sum, Avg

from .models import Supplier, SupplierProduct
from .serializers import (
    SupplierSerializer, SupplierCreateSerializer,
    SupplierStatsSerializer, SupplierProductSerializer
)

class SupplierViewSet(viewsets.ModelViewSet):
    queryset = Supplier.objects.filter(status='active')
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['supplier_type', 'status', 'country']
    search_fields = ['name', 'supplier_code', 'contact_person', 'phone', 'email']
    ordering_fields = ['name', 'total_spent', 'created_at']
    ordering = ['name']

    def get_serializer_class(self):
        if self.action == 'create':
            return SupplierCreateSerializer
        return SupplierSerializer

    @action(detail=True, methods=['get'])
    def products(self, request, pk=None):
        """Продукты поставщика"""
        supplier = self.get_object()
        products = supplier.supplied_products.all()
        serializer = SupplierProductSerializer(products, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def add_product(self, request, pk=None):
        """Добавить продукт поставщику"""
        supplier = self.get_object()
        
        serializer = SupplierProductSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(supplier=supplier)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['get'])
    def stats(self, request):
        """Статистика по поставщикам"""
        stats = {
            'total_suppliers': Supplier.objects.count(),
            'active_suppliers': Supplier.objects.filter(status='active').count(),
            'by_type': dict(Supplier.objects.values('supplier_type').annotate(count=Count('id'))),
            'top_suppliers': list(Supplier.objects.order_by('-total_spent')[:5].values(
                'name', 'total_spent', 'total_orders'
            )),
            'total_spent': Supplier.objects.aggregate(total=Sum('total_spent'))['total'] or 0,
        }
        
        serializer = SupplierStatsSerializer(stats)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def activate(self, request, pk=None):
        """Активировать поставщика"""
        supplier = self.get_object()
        supplier.status = 'active'
        supplier.save()
        return Response({'status': 'Supplier activated'})

    @action(detail=True, methods=['post'])
    def deactivate(self, request, pk=None):
        """Деактивировать поставщика"""
        supplier = self.get_object()
        supplier.status = 'inactive'
        supplier.save()
        return Response({'status': 'Supplier deactivated'})

    @action(detail=True, methods=['post'])
    def blacklist(self, request, pk=None):
        """Добавить поставщика в черный список"""
        supplier = self.get_object()
        supplier.status = 'blacklisted'
        supplier.save()
        return Response({'status': 'Supplier blacklisted'})

class SupplierProductViewSet(viewsets.ModelViewSet):
    queryset = SupplierProduct.objects.all()
    serializer_class = SupplierProductSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        queryset = super().get_queryset()
        
        # Фильтрация по поставщику
        supplier_id = self.request.query_params.get('supplier_id')
        if supplier_id:
            queryset = queryset.filter(supplier_id=supplier_id)
        
        # Фильтрация по продукту
        product_id = self.request.query_params.get('product_id')
        if product_id:
            queryset = queryset.filter(product_id=product_id)
        
        return queryset