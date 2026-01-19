# backend/app/products/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'products', views.ProductViewSet, basename='product')
router.register(r'categories', views.ProductCategoryViewSet, basename='productcategory')
router.register(r'price-history', views.ProductPriceHistoryViewSet, basename='productpricehistory')

urlpatterns = [
    path('', include(router.urls)),
]