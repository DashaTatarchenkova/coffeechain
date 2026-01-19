# backend/app/recipes/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'recipes', views.RecipeViewSet, basename='recipe')
router.register(r'products-list', views.ProductsListViewSet, basename='productslist')

urlpatterns = [
    path('', include(router.urls)),
] 