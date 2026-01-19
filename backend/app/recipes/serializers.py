# backend/app/recipes/serializers.py
from rest_framework import serializers
from .models import Recipe, ProductsList

class ProductsListSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True, allow_null=True)
    product_unit = serializers.CharField(source='product.unit', read_only=True, allow_null=True)
    
    class Meta:
        model = ProductsList
        fields = [
            'id', 'recipe', 'product', 'product_name', 'product_unit',
            'quantity', 'unit', 'unit_cost', 'total_cost', 'waste_percentage'
        ]
        read_only_fields = ['id', 'total_cost']

class RecipeSerializer(serializers.ModelSerializer):
    ingredients = ProductsListSerializer(many=True, read_only=True)
    
    class Meta:
        model = Recipe
        fields = [
            'id', 'recipe_code', 'recipe_name', 'category', 'subcategory',
            'description', 'short_description', 'ingredients_description',
            'price', 'cost', 'volume', 'profit_margin', 'preparation_time', 
            'status', 'is_available',  'season_start', 'season_end',
            'available_in_shops', 'available_in_regions', 'available_in_cities',
            'image', 'color_code', 'ingredients', 'created_at', 'updated_at'
        ]
        read_only_fields = [
            'id', 'recipe_code', 'cost', 'profit_margin', 'created_at', 'updated_at'
        ]

class RecipeCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Recipe
        fields = [
            'recipe_name', 'category', 'subcategory', 'description',
            'short_description', 'ingredients_description', 'price',
            'volume', 'preparation_time',   'season_start',
            'season_end', 'available_in_shops', 'image', 'color_code',
        ]

class RecipeStatsSerializer(serializers.Serializer):
    total_recipes = serializers.IntegerField()
    active_recipes = serializers.IntegerField()
    by_category = serializers.DictField()
    average_price = serializers.DecimalField(max_digits=8, decimal_places=2)
    average_cost = serializers.DecimalField(max_digits=8, decimal_places=2)
    popular_recipes = serializers.ListField(child=serializers.DictField())