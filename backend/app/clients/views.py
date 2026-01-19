# backend/app/clients/views.py
from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Sum, Avg

from .models import Client
from .serializers import (
    ClientSerializer, ClientCreateSerializer, ClientStatsSerializer
)

class ClientViewSet(viewsets.ModelViewSet):
    queryset = Client.objects.all()
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['status', 'user_id']
    search_fields = ['name', 'client_id', 'phone', 'email']
    ordering_fields = ['name', 'created_at', 'total_spent', 'total_orders']
    ordering = ['name']

    def get_serializer_class(self):
        if self.action == 'create':
            return ClientCreateSerializer
        return ClientSerializer

    def get_queryset(self):
        """
        Позволяет фильтровать клиентов по user_id (CustomUser.id)
        GET /clients/?user_id=<uuid>
        """
        queryset = super().get_queryset()

        user_id = self.request.query_params.get('user_id')
        if user_id:
            queryset = queryset.filter(user__id=user_id)

        return queryset

    @action(detail=False, methods=['get'])
    def stats(self, request):
        """Статистика по клиентам"""
        today = timezone.now().date()
        week_ago = today - timedelta(days=7)

        stats = {
            'total_clients': Client.objects.count(),
            'active_clients': Client.objects.filter(status='is_active').count(),
            'new_clients_today': Client.objects.filter(created_at__date=today).count(),
            'average_order_value': Client.objects.aggregate(avg=Avg('average_order_value'))['avg'] or 0,
            'total_revenue': Client.objects.aggregate(total=Sum('total_spent'))['total'] or 0
        }

        serializer = ClientStatsSerializer(stats)
        return Response(serializer.data)

    def perform_destroy(self, instance):
        """Мягкое удаление клиента"""
        instance.status = 'non_active'
        instance.save()
