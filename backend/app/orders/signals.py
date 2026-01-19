# backend/app/orders/signals.py
from django.db.models.signals import post_save
from django.db import models, transaction
from django.dispatch import receiver
from decimal import Decimal


from .models import Order
from orders.services.stock import deduct_products_for_order
from coffeeshops.models import CoffeeShop
from clients.models import Client

@receiver(post_save, sender=Order)
def update_client_stats(sender, instance: Order, created, **kwargs):
    """
    Обновление статистики клиента (total_orders, total_spent, average_order_value)
    после того, как заказ COMPLETED и оплачен
    """
    client = instance.client
    if not client:
        return

    # Проверяем условия
    if instance.status != Order.Status.COMPLETED or not instance.payment_status:
        return

    # Чтобы не дублировать расчёты, проверяем флаг is_accounted_for_client
    if getattr(instance, 'is_accounted_for_client', False):
        return

    with transaction.atomic():
        # Обновляем total_orders и total_spent
        client.total_orders = models.F('total_orders') + 1
        client.total_spent = models.F('total_spent') + instance.total_amount
        client.save(update_fields=['total_orders', 'total_spent'])

        # Пересчитываем average_order_value
        client.refresh_from_db()  # подтягиваем актуальные F()
        client.average_order_value = (client.total_spent / client.total_orders) if client.total_orders > 0 else Decimal('0.00')
        client.save(update_fields=['average_order_value'])

        # Помечаем заказ как учтённый для клиента
        instance.is_accounted_for_client = True
        instance.save(update_fields=['is_accounted_for_client'])

@receiver(post_save, sender=Order)
def update_coffee_shop_stats(sender, instance: Order, created, **kwargs):
    """
    Обновляем статистику кофейни,
    когда заказ ПЕРЕХОДИТ в COMPLETED и оплачен
    """

    # Уже учтён — ничего не делаем
    if instance.is_accounted:
        return

    # Проверяем условия
    if instance.status != Order.Status.COMPLETED:
        return

    if not instance.payment_status:
        return

    coffee_shop = instance.coffee_shop
    if not coffee_shop:
        return

    # Атомарно обновляем статистику
    with transaction.atomic():
        coffee_shop.total_orders = models.F('total_orders') + 1
        coffee_shop.total_revenue = models.F('total_revenue') + instance.total_amount
        coffee_shop.save(update_fields=['total_orders', 'total_revenue'])

        # Помечаем заказ как учтённый
        instance.is_accounted = True
        instance.save(update_fields=['is_accounted'])


@receiver(post_save, sender=Order)
def deduct_stock_on_completed_order(sender, instance: Order, **kwargs):
    """
    Списание остатков при выполнении и оплате заказа
    """
    if (
        instance.status == Order.Status.COMPLETED and
        instance.payment_status and
        not instance.is_stock_deducted
    ):
        deduct_products_for_order(instance)

