# backend/app/purchases/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'purchases', views.PurchaseViewSet, basename='purchase')
router.register(r'purchase-items', views.PurchaseItemViewSet, basename='purchaseitem')

urlpatterns = [
    path('', include(router.urls)),
]