# backend/app/regions/views.py
from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend

from .models import Region
from .serializers import RegionSerializer, RegionCreateSerializer, RegionWithStatsSerializer

class RegionViewSet(viewsets.ModelViewSet):
    queryset = Region.objects.all()
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['city', 'region_type', 'is_active']
    search_fields = ['name', 'region_code']
    ordering_fields = ['name', 'created_at', 'total_shops']
    ordering = ['city__name', 'name']

    def get_serializer_class(self):
        if self.action == 'create':
            return RegionCreateSerializer
        elif self.action in ['stats']:
            return RegionWithStatsSerializer
        return RegionSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        
        # Фильтрация по city_id из query params
        city_id = self.request.query_params.get('city_id')
        if city_id:
            queryset = queryset.filter(city_id=city_id)
        
        return queryset

    @action(detail=False, methods=['get'])
    def by_city(self, request):
        """Получить районы по городу"""
        city_id = request.query_params.get('city_id')
        if not city_id:
            return Response(
                {'error': 'city_id parameter is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        regions = self.queryset.filter(city_id=city_id)
        serializer = self.get_serializer(regions, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['get'])
    def summary(self, request, pk=None):
        """Сводная информация по району"""
        region = self.get_object()
        
        # Здесь можно добавить логику для получения статистики
        # из других микросервисов
        
        serializer = self.get_serializer(region)
        data = serializer.data
        
        # Добавляем дополнительные данные
        data.update({
            'shops_count': 0,  # Будет заполнено через API CoffeeShops Service
            'staff_count': 0,  # Будет заполнено через API Staff Service
            'recent_orders': 0  # Будет заполнено через API Orders Service
        })
        
        return Response(data)

    @action(detail=True, methods=['patch'])
    def update_stats(self, request, pk=None):
        """Обновить статистику района"""
        region = self.get_object()
        
        # Здесь можно обновить статистику на основе данных из других сервисов
        
        return Response({'status': 'Stats updated successfully'})

    def perform_destroy(self, instance):
        """Мягкое удаление района"""
        instance.is_active = False
        instance.save()