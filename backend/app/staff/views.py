# backend/app/staff/views.py
from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Count, Avg

from .models import Staff, StaffSchedule
from .serializers import (
    StaffSerializer, StaffCreateSerializer,
    StaffScheduleSerializer, StaffStatsSerializer
)

class StaffViewSet(viewsets.ModelViewSet):
    queryset = Staff.objects.all()
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['coffee_shop', 'network_role', 'shift', 'employment_type', 'status']
    search_fields = ['name', 'surname', 'employee_id', 'email', 'personal_phone']
    ordering_fields = ['surname', 'name', 'hire_date', 'network_role']
    ordering = ['surname', 'name']

    def get_serializer_class(self):
        if self.action == 'create':
            return StaffCreateSerializer
        return StaffSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        
        # Фильтрация по кофейне
        coffee_shop_id = self.request.query_params.get('coffee_shop_id')
        if coffee_shop_id:
            queryset = queryset.filter(coffee_shop_id=coffee_shop_id)
        
        # Фильтрация по роли
        role = self.request.query_params.get('role')
        if role:
            queryset = queryset.filter(network_role=role)
        
        return queryset

    @action(detail=False, methods=['get'])
    def by_shop(self, request):
        """Получить сотрудников по кофейне"""
        coffee_shop_id = request.query_params.get('coffee_shop_id')
        if not coffee_shop_id:
            return Response(
                {'error': 'coffee_shop_id parameter is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        staff = self.queryset.filter(coffee_shop_id=coffee_shop_id)
        serializer = self.get_serializer(staff, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['get'])
    def schedule(self, request, pk=None):
        """Получить график работы сотрудника"""
        staff = self.get_object()
        schedules = StaffSchedule.objects.filter(staff=staff)
        serializer = StaffScheduleSerializer(schedules, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def update_schedule(self, request, pk=None):
        """Обновить график работы сотрудника"""
        staff = self.get_object()
        
        serializer = StaffScheduleSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(staff=staff)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['get'])
    def stats(self, request):
        """Статистика по сотрудникам"""
        stats = {
            'total_staff': Staff.objects.count(),
            'active_staff': Staff.objects.filter(status='is_active').count(),
            'by_role': dict(Staff.objects.values('network_role').annotate(count=Count('id'))),
            'by_shop': dict(Staff.objects.values('coffee_shop__name').annotate(count=Count('id'))),
            'average_salary': Staff.objects.filter(salary__isnull=False).aggregate(Avg('salary'))['salary__avg'] or 0
        }
        
        serializer = StaffStatsSerializer(stats)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def activate(self, request, pk=None):
        """Активировать сотрудника"""
        staff = self.get_object()
        staff.status = 'is_active'
        staff.save()
        return Response({'status': 'Staff activated'})

    @action(detail=True, methods=['post'])
    def deactivate(self, request, pk=None):
        """Деактивировать сотрудника"""
        staff = self.get_object()
        staff.status = 'non_active'
        staff.save()
        return Response({'status': 'Staff deactivated'})

    def perform_destroy(self, instance):
        """Мягкое удаление сотрудника"""
        instance.status = 'non_active'
        instance.save()

class StaffScheduleViewSet(viewsets.ModelViewSet):
    queryset = StaffSchedule.objects.all()
    serializer_class = StaffScheduleSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        queryset = super().get_queryset()
        
        # Фильтрация по сотруднику
        staff_id = self.request.query_params.get('staff_id')
        if staff_id:
            queryset = queryset.filter(staff_id=staff_id)
        
        # Фильтрация по неделе
        week_start = self.request.query_params.get('week_start')
        if week_start:
            queryset = queryset.filter(week_start=week_start)
        
        return queryset