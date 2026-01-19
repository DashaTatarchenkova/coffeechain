from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rest_framework import permissions
from django.http import JsonResponse

# Health check endpoint
def health_check(request):

    return JsonResponse({
        "status": "healthy",
        "service": "coffee-chain-backend",
        "version": "1.0.0"
    })

# Swagger documentation
# Настройка схемы для Swagger
schema_view = None

try:
    from drf_yasg.views import get_schema_view
    from drf_yasg import openapi
    
    schema_view = get_schema_view(
        openapi.Info(
            title="Coffee Chain API",
            default_version='v1',
            description="Информационно-аналитическая система управления сетью кофеен",
            contact=openapi.Contact(email="support@coffeechain.com"),
            license=openapi.License(name="MIT License"),
        ),
        public=True,
        permission_classes=(permissions.AllowAny,),
    )
except Exception as e:
    print(f"Warning: Could not configure drf-yasg: {e}")

urlpatterns = [
    # admin
    path("admin/", admin.site.urls),
    # Health check
    path('health/', health_check),

    # Prometheus
    path('', include('django_prometheus.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

# Добавляем Swagger только если он успешно настроен
if schema_view:
    urlpatterns += [
        path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
        path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
        path('swagger.json', schema_view.without_ui(cache_timeout=0), name='schema-json'),
        path('swagger.yaml', schema_view.without_ui(cache_timeout=0), name='schema-yaml'),
    ]

urlpatterns += [
    # API
    path('api/users/', include('users.urls')),
    path('api/staff/', include('staff.urls')),
    path('api/clients/', include('clients.urls')),
    path('api/orders/', include('orders.urls')),
    path('api/recipes/', include('recipes.urls')),
    path('api/products/', include('products.urls')),
    path('api/purchases/', include('purchases.urls')),
    path('api/suppliers/', include('suppliers.urls')),
    path('api/warehouse/', include('warehouse.urls')),
    path('api/cities/', include('cities.urls')),
    path('api/regions/', include('regions.urls')),
    path('api/coffeeshops/', include('coffeeshops.urls')),
    path('api/organization/', include('organization.urls')),
]