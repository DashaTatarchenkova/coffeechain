# backend/app/cities/views.py
from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Count
from django.utils import timezone

from .models import City
from .serializers import CitySerializer, CityCreateSerializer, CityStatsSerializer

class CityViewSet(viewsets.ModelViewSet):
    queryset = City.objects.filter(is_active=True)
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['country', 'currency']
    search_fields = ['name', 'city_code', 'country']
    ordering_fields = ['name', 'created_at']
    ordering = ['name']

    def get_serializer_class(self):
        if self.action == 'create':
            return CityCreateSerializer
        return CitySerializer

    @action(detail=False, methods=['get'])
    def stats(self, request):
        """Статистика по всем городам"""
        # Здесь можно добавить логику для агрегации данных
        stats_data = {
            'total_cities': City.objects.filter(is_active=True).count(),
            'total_active_cities': City.objects.filter(is_active=True).count(),
            'countries': list(City.objects.values('country').annotate(count=Count('id')))
        }
        return Response(stats_data)

    @action(detail=True, methods=['get'])
    def summary(self, request, pk=None):
        """Сводная информация по городу"""
        city = self.get_object()
        
        # Здесь можно добавить логику для получения статистики
        # из других микросервисов через API вызовы
        
        summary_data = {
            'city': CitySerializer(city).data,
            'regions_count': 0,  # Будет заполнено через API Regions Service
            'shops_count': 0,    # Будет заполнено через API CoffeeShops Service
            'recent_activity': {}
        }
        return Response(summary_data)

    def perform_destroy(self, instance):
        """Мягкое удаление города"""
        instance.is_active = False
        instance.save()