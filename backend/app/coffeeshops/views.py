# backend/app/coffeeshops/views.py
from rest_framework import viewsets, status, filters
from rest_framework.decorators import action, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from django.utils import timezone
from datetime import timedelta

from orders.models import Order
from django.db.models import Sum, Count
from decimal import Decimal

from .models import CoffeeShop, CoffeeShopSettings
from .serializers import (
    CoffeeShopSerializer, CoffeeShopCreateSerializer,
    CoffeeShopSettingsSerializer, CoffeeShopStatsSerializer
)

class CoffeeShopViewSet(viewsets.ModelViewSet):
    queryset = CoffeeShop.objects.all()
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['region', 'status', 'region__city']
    search_fields = ['name', 'shop_code', 'address', 'phone']
    ordering_fields = ['name', 'created_at', 'total_revenue', 'total_orders']
    ordering = ['region__city__name', 'region__name', 'name']

    def get_serializer_class(self):
        if self.action == 'create':
            return CoffeeShopCreateSerializer
        return CoffeeShopSerializer

    def get_permissions(self):
        if self.action in ['list', 'summary']:  
            return [AllowAny()]
        return super().get_permissions()
    
    def get_queryset(self):
        queryset = super().get_queryset()
        permission_classes = [IsAuthenticated]  # по умолчанию
        
        # Фильтрация по региону
        region_id = self.request.query_params.get('region_id')
        if region_id:
            queryset = queryset.filter(region_id=region_id)
        
        # Фильтрация по городу
        city_id = self.request.query_params.get('city_id')
        if city_id:
            queryset = queryset.filter(region__city_id=city_id)
        
        # Фильтрация по статусу
        status_filter = self.request.query_params.get('status')
        if status_filter:
            queryset = queryset.filter(status=status_filter)
        
        return queryset

    @action(detail=True, methods=['get'])
    def shop_settings(self, request, pk=None):
        """Получить настройки кофейни"""
        coffee_shop = self.get_object()
        settings, created = CoffeeShopSettings.objects.get_or_create(
            coffee_shop=coffee_shop
        )
        serializer = CoffeeShopSettingsSerializer(settings)
        return Response(serializer.data)

    @action(detail=True, methods=['put', 'patch'])
    def update_shop_settings(self, request, pk=None):
        """Обновить настройки кофейни"""
        coffee_shop = self.get_object()
        settings, created = CoffeeShopSettings.objects.get_or_create(
            coffee_shop=coffee_shop
        )
        
        serializer = CoffeeShopSettingsSerializer(
            settings, data=request.data, partial=True
        )
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=True, methods=['get'])
    def stats(self, request, pk=None):
        """
        Статистика по кофейне
        """
        coffee_shop = self.get_object()
        now = timezone.now()

        orders = Order.objects.filter(
            coffee_shop=coffee_shop,
            status=Order.Status.COMPLETED,
            payment_status=True
        )
        
        # === БАЗОВЫЕ ПОКАЗАТЕЛИ ===
        total_orders = coffee_shop.total_orders
        total_revenue = coffee_shop.total_revenue

        # === ПЛАН ===
        monthly_target = coffee_shop.monthly_target or Decimal('0.00')
        plan_completion_percent = (
            (total_revenue / monthly_target * 100)
            if monthly_target > 0 else 0
        )

        # === ПЕРИОДЫ ===
        start_of_day = now.replace(hour=0, minute=0, second=0, microsecond=0)
        start_of_week = start_of_day - timedelta(days=start_of_day.weekday())
        start_of_month = start_of_day.replace(day=1)

        def aggregate_from(date_from):
            return orders.filter(order_date__gte=date_from).aggregate(
                revenue=Sum('total_amount'),
                count=Count('id')
            )

        day_stats = aggregate_from(start_of_day)
        week_stats = aggregate_from(start_of_week)
        month_stats = aggregate_from(start_of_month)

        # === СРЕДНИЙ ДОХОД ===
        avg_daily_revenue = (
            month_stats['revenue'] / now.day
            if month_stats['revenue'] and now.day > 0 else 0
        )

        avg_weekly_revenue = avg_daily_revenue * 7
        avg_monthly_revenue = avg_daily_revenue * 30

        # === МАРЖИНАЛЬНАЯ ПРИБЫЛЬ ===
        # Простейшая версия (можно улучшать)
        total_cost = orders.aggregate(
            cost=Sum('subtotal')
        )['cost'] or Decimal('0.00')

        marginal_profit = total_revenue - total_cost

        stats_data = {
            'total_orders': total_orders,
            'total_revenue': total_revenue,

            'monthly_target': monthly_target,
            'plan_completion_percent': round(plan_completion_percent, 2),

            'today_orders': day_stats['count'] or 0,
            'today_revenue': day_stats['revenue'] or 0,

            'week_orders': week_stats['count'] or 0,
            'week_revenue': week_stats['revenue'] or 0,

            'month_orders': month_stats['count'] or 0,
            'month_revenue': month_stats['revenue'] or 0,

            'avg_daily_revenue': round(avg_daily_revenue, 2),
            'avg_weekly_revenue': round(avg_weekly_revenue, 2),
            'avg_monthly_revenue': round(avg_monthly_revenue, 2),

            'marginal_profit': marginal_profit,
        }

        serializer = CoffeeShopStatsSerializer(stats_data)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def summary(self, request):
        """Сводная информация по всем кофейням"""
        now = timezone.now()
        shops = self.get_queryset()

        # Все COMPLETED и оплаченные заказы
        orders = Order.objects.filter(
            coffee_shop__in=shops,
            status=Order.Status.COMPLETED,
            payment_status=True
        )

        # === БАЗОВЫЕ ПОКАЗАТЕЛИ ===
        total_orders = sum(shop.total_orders for shop in shops)
        total_revenue = sum(shop.total_revenue for shop in shops)

        # === ПЛАН ===
        monthly_target = sum(shop.monthly_target or Decimal('0.00') for shop in shops)
        plan_completion_percent = (
            (total_revenue / monthly_target * 100)
            if monthly_target > 0 else 0
        )

        # === ПЕРИОДЫ ===
        start_of_day = now.replace(hour=0, minute=0, second=0, microsecond=0)
        start_of_week = start_of_day - timedelta(days=start_of_day.weekday())
        start_of_month = start_of_day.replace(day=1)
        def aggregate_from(date_from):
            return orders.filter(order_date__gte=date_from).aggregate(
                revenue=Sum('total_amount'),
                count=Count('id')
            )

        day_stats = aggregate_from(start_of_day)
        week_stats = aggregate_from(start_of_week)
        month_stats = aggregate_from(start_of_month)

        # === СРЕДНИЙ ДОХОД ===
        avg_daily_revenue = (
            (month_stats['revenue'] or Decimal('0.00')) / now.day
            if now.day > 0 else 0
        )
        avg_weekly_revenue = avg_daily_revenue * 7
        avg_monthly_revenue = avg_daily_revenue * 30

        # === МАРЖИНАЛЬНАЯ ПРИБЫЛЬ ===
        total_cost = orders.aggregate(
            cost=Sum('subtotal')
        )['cost'] or Decimal('0.00')
        marginal_profit = total_revenue - total_cost


        summary_data = {
            'total_orders': total_orders,
            'total_revenue': total_revenue,
            'total_shops': shops.count(),

            'monthly_target': monthly_target,
            'plan_completion_percent': round(plan_completion_percent, 2),

            'today_orders': day_stats['count'] or 0,
            'today_revenue': day_stats['revenue'] or 0,

            'week_orders': week_stats['count'] or 0,
            'week_revenue': week_stats['revenue'] or 0,

            'month_orders': month_stats['count'] or 0,
            'month_revenue': month_stats['revenue'] or 0,

            'avg_daily_revenue': round(avg_daily_revenue, 2),
            'avg_weekly_revenue': round(avg_weekly_revenue, 2),
            'avg_monthly_revenue': round(avg_monthly_revenue, 2),

            'marginal_profit': marginal_profit,
        }

        serializer = CoffeeShopStatsSerializer(summary_data)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def activate(self, request, pk=None):
        coffee_shop = self.get_object()
        coffee_shop.status = CoffeeShop.ShopStatus.ACTIVE
        coffee_shop.save()
        return Response({'status': 'Coffee shop activated'})

    @action(detail=True, methods=['post'])
    def deactivate(self, request, pk=None):
        coffee_shop = self.get_object()
        coffee_shop.status = CoffeeShop.ShopStatus.TEMPORARY_CLOSED  # Или CLOSED
        coffee_shop.save()
        return Response({'status': 'Coffee shop deactivated'})