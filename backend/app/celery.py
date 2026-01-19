import os
from celery import Celery
from kombu import Exchange, Queue

# Устанавливаем переменную окружения для настроек Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'app.settings')

app = Celery('coffee_chain')

# Загружаем настройки из Django settings с префиксом CELERY_
app.config_from_object('django.conf:settings', namespace='CELERY')

# Конфигурация очередей RabbitMQ
app.conf.task_queues = (
    Queue('default', Exchange('default'), routing_key='default'),
    Queue('orders', Exchange('orders'), routing_key='orders'),
    Queue('reports', Exchange('reports'), routing_key='reports'),
    Queue('emails', Exchange('emails'), routing_key='emails'),
    Queue('dead_letter', Exchange(''), routing_key='dead_letter'),
)

# Настройки для RabbitMQ
app.conf.task_default_queue = 'default'
app.conf.task_default_exchange = 'default'
app.conf.task_default_routing_key = 'default'
app.conf.task_default_exchange_type = 'direct'

# Автоматически находим задачи в приложениях
app.autodiscover_tasks()

@app.task(bind=True, ignore_result=True)
def debug_task(self):
    print(f'Request: {self.request!r}')