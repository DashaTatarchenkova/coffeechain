# backend/app/recipes/models.py
from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal
import uuid

class Recipe(models.Model):
    class Category(models.TextChoices):
        COFFEE = 'coffee', 'Кофе'
        TEA = 'tea', 'Чай'
        COLD_DRINKS = 'cold_drinks', 'Холодные напитки'
        BREAKFAST = 'breakfast', 'Завтраки'
        SANDWICHES = 'sandwiches', 'Сэндвичи'
        DESSERTS = 'desserts', 'Десерты'
        SNACKS = 'snacks', 'Закуски'
        SALADS = 'salads', 'Салаты'
        PASTRIES = 'pastries', 'Выпечка'
    
    class RecipeStatus(models.TextChoices):
        ACTIVE = 'active', 'Активен'
        SEASONAL = 'seasonal', 'Сезонный'
        PROMOTIONAL = 'promotional', 'Акционный'
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    recipe_code = models.CharField(max_length=50, unique=True, db_index=True)  # REC-001
    
    # Основная информация
    recipe_name = models.CharField(max_length=255)
    category = models.CharField(max_length=50, choices=Category.choices)
    subcategory = models.CharField(max_length=50, blank=True)  # espresso, filter, iced, etc.
    volume = models.CharField(max_length=20, blank=True)

    # Описание
    description = models.TextField(blank=True)  # Маркетинговое описание
    short_description = models.CharField(max_length=255, blank=True)
    ingredients_description = models.TextField(blank=True)  # Для меню: "кофе, молоко, сахар"

    
    # Цена и стоимость
    price = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.00'))]
    )
    cost = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        default=Decimal('0.00'),
        validators=[MinValueValidator(Decimal('0.00'))]
    )
    profit_margin = models.DecimalField(max_digits=5, decimal_places=2, default=0)  # В процентах
    
    # Приготовление
    preparation_time = models.PositiveIntegerField(default=5, help_text="Время приготовления в минутах")
    
    # Статус и доступность
    status = models.CharField(max_length=20, choices=RecipeStatus.choices, default=RecipeStatus.ACTIVE)
    is_available = models.BooleanField(default=True)
    season_start = models.DateField(null=True, blank=True)
    season_end = models.DateField(null=True, blank=True)
    
    # Настройки сети
    available_in_shops = models.JSONField(default=list, blank=True)  # shop_ids где доступен
    available_in_regions = models.JSONField(default=list, blank=True)  # region_ids
    available_in_cities = models.JSONField(default=list, blank=True)  # city_ids
    
    # Медиа
    image = models.ImageField(upload_to='recipes/', blank=True, null=True)
    color_code = models.CharField(max_length=7, default='#000000')  # Цвет для отображения
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'recipes'
        verbose_name = 'Рецепт'
        verbose_name_plural = 'Рецепты'
        ordering = ['category', 'recipe_name']
        indexes = [
            models.Index(fields=['category', 'is_available']),
            models.Index(fields=['status']),
        ]
    
    def __str__(self):
        return f"{self.recipe_name} ({self.get_category_display()})"
    
    def save(self, *args, **kwargs):
        # Автогенерация recipe_code
        if not self.recipe_code:
            category_prefix = self.category[:3].upper() if self.category else 'REC'
            
            last_recipe = Recipe.objects.filter(category=self.category).order_by('recipe_code').last()
            next_num = 1
            if last_recipe and last_recipe.recipe_code:
                try:
                    last_num = int(last_recipe.recipe_code.split('-')[-1])
                    next_num = last_num + 1
                except:
                    pass
            
            self.recipe_code = f"{category_prefix}-{next_num:04d}"
        
        # Расчет маржи
        if self.price > 0 and self.cost > 0:
            self.profit_margin = ((self.price - self.cost) / self.price) * 100
        
        super().save(*args, **kwargs)

class ProductsList(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE, related_name='ingredients')
    
    # Связь с продуктом
    product = models.ForeignKey('products.Product', on_delete=models.PROTECT, null=True, blank=True)
    product_name = models.CharField(max_length=255)
    product_unit = models.CharField(max_length=50, default='г')
    
    # Количество
    quantity = models.DecimalField(
        max_digits=10,
        decimal_places=3,
        validators=[MinValueValidator(Decimal('0.001'))]
    )
    unit = models.CharField(max_length=50)
    
    # Стоимость ингредиента
    unit_cost = models.DecimalField(max_digits=8, decimal_places=2, default=Decimal('0.00'))
    total_cost = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0.00'))
    
    # Производственные потери
    waste_percentage = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'products_list'
        verbose_name = 'Ингредиент рецепта'
        verbose_name_plural = 'Ингредиенты рецептов'
        unique_together = ['recipe', 'product']
        indexes = [
            models.Index(fields=['product', 'recipe']),
        ]
    
    def __str__(self):
        return f"{self.product_name}: {self.quantity} {self.unit} for {self.recipe.recipe_name}"
    
    def save(self, *args, **kwargs):
        # Расчет стоимости
        self.total_cost = self.unit_cost * self.quantity
        
        # Обновление стоимости рецепта
        super().save(*args, **kwargs)
        
        if self.recipe:
            total_cost = sum(item.total_cost for item in self.recipe.ingredients.all())