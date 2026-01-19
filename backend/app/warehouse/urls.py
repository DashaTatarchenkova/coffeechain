# backend/app/warehouse/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'warehouses', views.WarehouseViewSet, basename='warehouse')
router.register(r'stocks', views.StockViewSet, basename='stock')
router.register(r'movements', views.StockMovementViewSet, basename='stockmovement')

urlpatterns = [
    path('', include(router.urls)),
]