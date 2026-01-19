# backend/app/staff/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views
from rest_framework_simplejwt.views import TokenRefreshView

router = DefaultRouter()
router.register(r'staff', views.StaffViewSet, basename='staff')
router.register(r'schedules', views.StaffScheduleViewSet, basename='staffschedule')


urlpatterns = [
    path('', include(router.urls)),
]