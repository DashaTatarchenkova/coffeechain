from django.db import transaction
from decimal import Decimal
from products.models import Product
from recipes.models import ProductsList
from orders.models import Order

def deduct_products_for_order(order: Order):
    """
    Списывает продукты по рецептам заказа
    """
    if order.is_stock_deducted:
        return

    with transaction.atomic():
        for item in order.items.select_related('recipe'):
            if not item.recipe:
                continue

            ingredients = ProductsList.objects.select_related('product')\
                .filter(recipe=item.recipe)

            for ingredient in ingredients:
                if not ingredient.product:
                    continue

                product = ingredient.product

                required_amount = ingredient.quantity * Decimal(item.quantity)

                # списываем
                product.amount = product.amount - required_amount
                product.save(update_fields=['amount'])

                # обновляем статус
                product.update_status_by_stock()

        order.is_stock_deducted = True
        order.save(update_fields=['is_stock_deducted'])
