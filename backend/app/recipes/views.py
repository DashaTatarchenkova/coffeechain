# backend/app/recipes/views.py
from rest_framework import viewsets, status, filters
from rest_framework.decorators import action, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Count, Avg, Sum

from .models import Recipe, ProductsList
from .serializers import (
    RecipeSerializer, RecipeCreateSerializer, RecipeStatsSerializer,
    ProductsListSerializer
)

class RecipeViewSet(viewsets.ModelViewSet):
    queryset = Recipe.objects.filter(is_available=True)
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['category', 'status', 'is_available']
    search_fields = ['recipe_name', 'recipe_code', 'description', 'ingredients_description']
    ordering_fields = ['recipe_name', 'price', 'preparation_time', 'created_at']
    ordering = ['category', 'recipe_name']

    def get_serializer_class(self):
        if self.action == 'create':
            return RecipeCreateSerializer
        return RecipeSerializer
    
    def get_permissions(self):
        if self.action in ['list']:  
            return [AllowAny()]
        return super().get_permissions()

    @action(detail=True, methods=['get'])
    def ingredients(self, request, pk=None):
        """Получить ингредиенты рецепта"""
        recipe = self.get_object()
        ingredients = recipe.ingredients.all()
        serializer = ProductsListSerializer(ingredients, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def add_ingredient(self, request, pk=None):
        """Добавить ингредиент в рецепт"""
        recipe = self.get_object()
        
        serializer = ProductsListSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(recipe=recipe)
            
            # Пересчитать стоимость рецепта
            recipe.cost = sum(
                ingredient.total_cost 
                for ingredient in recipe.ingredients.all()
            )
            if recipe.price > 0:
                recipe.profit_margin = ((recipe.price - recipe.cost) / recipe.price) * 100
            recipe.save()
            
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=True, methods=['post'])
    def duplicate(self, request, pk=None):
        """Дублировать рецепт"""
        recipe = self.get_object()
        
        # Создать копию рецепта
        new_recipe = Recipe.objects.create(
            recipe_name=f"{recipe.recipe_name} (Copy)",
            category=recipe.category,
            subcategory=recipe.subcategory,
            description=recipe.description,
            short_description=recipe.short_description,
            ingredients_description=recipe.ingredients_description,
            price=recipe.price,
            cost=recipe.cost,
            preparation_time=recipe.preparation_time,
            status='testing',
            is_available=False,
            season_start=recipe.season_start,
            season_end=recipe.season_end,
            image_url=recipe.image_url,
            color_code=recipe.color_code,
        )
        
        # Копировать ингредиенты
        for ingredient in recipe.ingredients.all():
            ProductsList.objects.create(
                recipe=new_recipe,
                product=ingredient.product,
                quantity=ingredient.quantity,
                unit=ingredient.unit,
                unit_cost=ingredient.unit_cost,
                is_optional=ingredient.is_optional,
                can_substitute=ingredient.can_substitute,
                substitute_product_ids=ingredient.substitute_product_ids,
                waste_percentage=ingredient.waste_percentage
            )
        
        return Response(
            RecipeSerializer(new_recipe).data,
            status=status.HTTP_201_CREATED
        )

    @action(detail=False, methods=['get'])
    def stats(self, request):
        """Статистика по рецептам"""
        stats = {
            'total_recipes': Recipe.objects.count(),
            'active_recipes': Recipe.objects.filter(is_available=True).count(),
            'by_category': dict(Recipe.objects.values('category').annotate(count=Count('id'))),
            'average_price': Recipe.objects.aggregate(avg=Avg('price'))['avg'] or 0,
            'average_cost': Recipe.objects.aggregate(avg=Avg('cost'))['avg'] or 0,
            'popular_recipes': []  # Можно заполнить из Orders Service
        }
        
        serializer = RecipeStatsSerializer(stats)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def activate(self, request, pk=None):
        """Активировать рецепт"""
        recipe = self.get_object()
        recipe.is_available = True
        recipe.save()
        return Response({'status': 'Recipe activated'})

    @action(detail=True, methods=['post'])
    def deactivate(self, request, pk=None):
        """Деактивировать рецепт"""
        recipe = self.get_object()
        recipe.is_available = False
        recipe.save()
        return Response({'status': 'Recipe deactivated'})

class ProductsListViewSet(viewsets.ModelViewSet):
    queryset = ProductsList.objects.all()
    serializer_class = ProductsListSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        queryset = super().get_queryset()
        
        # Фильтрация по рецепту
        recipe_id = self.request.query_params.get('recipe_id')
        if recipe_id:
            queryset = queryset.filter(recipe_id=recipe_id)
        
        # Фильтрация по продукту
        product_id = self.request.query_params.get('product_id')
        if product_id:
            queryset = queryset.filter(product_id=product_id)
        
        return queryset