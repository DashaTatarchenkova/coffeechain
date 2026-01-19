# backend/app/users/urls.py
from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from . import views

urlpatterns = [
    # Аутентификация
    path('register/', views.RegisterView.as_view(), name='user-register'),
    path('login/', views.LoginView.as_view(), name='user-login'),
    path('logout/', views.LogoutView.as_view(), name='user-logout'),
    path('register/staff/', views.StaffRegisterView.as_view(), name='staff-register'),
    
    # JWT
    path('token/refresh/', TokenRefreshView.as_view(), name='token-refresh'),
    
    # Профиль
    path('profile/', views.UserProfileView.as_view(), name='user-profile'),
    path('change-password/', views.ChangePasswordView.as_view(), name='change-password'),
    
    # Административные
    path('users/', views.UserListView.as_view(), name='user-list'),
]