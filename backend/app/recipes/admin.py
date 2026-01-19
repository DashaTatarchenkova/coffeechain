from django.contrib import admin
from django.utils.html import format_html
from .models import Recipe, ProductsList
from django.utils.safestring import mark_safe

class ProductsListInline(admin.TabularInline):
    model = ProductsList
    extra = 0
    readonly_fields = ('product_name', 'total_cost')
    fields = ('product', 'product_name', 'quantity', 'unit', 'unit_cost', 'total_cost', 'waste_percentage')
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('product')

@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
    list_display = ('recipe_name', 'recipe_code', 'category', 'price', 'cost', 'profit_margin', 
                   'preparation_time', 'is_available', 'status', 'image_preview', 'volume')
    list_filter = ('category', 'status', 'is_available', 'created_at')
    search_fields = ('recipe_name', 'recipe_code', 'description')
    ordering = ('category', 'recipe_name')
    list_per_page = 30
    readonly_fields = ('recipe_code', 'created_at', 'updated_at', 'profit_margin', 'image_preview')
    inlines = [ProductsListInline]
    fieldsets = (
        ('Основная информация', {
            'fields': ('recipe_code', 'recipe_name', 'category', 'subcategory')
        }),
        ('Описание', {
            'fields': ('description', 'short_description', 'ingredients_description')
        }),
        ('Цена и стоимость', {
            'fields': ('price', 'cost', 'profit_margin', 'volume')
        }),
        ('Приготовление', {
            'fields': ('preparation_time',)
        }),
        ('Статус и доступность', {
            'fields': ('status', 'is_available', 'season_start', 'season_end')
        }),
        ('Доступность в сети', {
            'fields': ('available_in_shops', 'available_in_regions', 'available_in_cities'),
            'classes': ('collapse',)
        }),
        ('Медиа', {
            'fields': ('image', 'image_preview', 'color_code'),
            'classes': ('collapse',)
        }),
        ('Метаданные', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="max-height: 150px; max-width: 150px;" />', obj.image.url)
        return "Нет изображения"
    image_preview.short_description = 'Превью картинки'

@admin.register(ProductsList)
class ProductsListAdmin(admin.ModelAdmin):
    list_display = ('recipe_name', 'product_name', 'quantity', 'unit', 'unit_cost', 'total_cost')
    list_filter = ('recipe__category',)
    search_fields = ('recipe__recipe_name', 'product_name')
    ordering = ('recipe__recipe_name', 'product_name')
    fieldsets = (
        ('Основная информация', {
            'fields': ('recipe', 'product', 'product_name', 'product_unit')
        }),
        ('Количество и стоимость', {
            'fields': ('quantity', 'unit', 'unit_cost', 'total_cost')
        }),
        ('Производственные потери', {
            'fields': ('waste_percentage',)
        }),
    )
    
    def recipe_name(self, obj):
        return obj.recipe.recipe_name
    recipe_name.short_description = 'Рецепт'
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('recipe', 'product')