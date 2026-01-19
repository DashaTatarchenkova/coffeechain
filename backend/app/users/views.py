# backend/app/users/views.py
from rest_framework import generics, status, permissions, viewsets
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.decorators import action
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.views import TokenObtainPairView
# from rest_framework_simplejwt.models import OutstandingToken, BlacklistedToken
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.utils.crypto import get_random_string
from django.utils import timezone
from django.core.mail import send_mail
from django.conf import settings
from datetime import timedelta
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
import uuid

from .serializers import (
    UserRegisterSerializer, UserLoginSerializer,
    StaffRegisterSerializer, UserProfileSerializer,
    ChangePasswordSerializer
)
from .models import CustomUser

User = get_user_model()

@method_decorator(csrf_exempt, name='dispatch')
class RegisterView(generics.CreateAPIView):
    """Регистрация пользователя"""
    permission_classes = [permissions.AllowAny]
    serializer_class = UserRegisterSerializer
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            
            # Создать JWT токены
            refresh = RefreshToken.for_user(user)
            
            return Response({
                'refresh': str(refresh),
                'access': str(refresh.access_token),
                'user': {
                    'id': user.id,
                    'username': user.username,
                    'email': user.email,
                    'phone': user.phone,
                    'user_type': user.user_type,
                    'first_name': user.first_name,
                    'last_name': user.last_name,
                }
            }, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

class LoginView(APIView):
    """Вход пользователя"""
    permission_classes = [permissions.AllowAny]
    
    def post(self, request):
        serializer = UserLoginSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.validated_data['user']
            
            # Обновить последний IP
            user.last_login_ip = self.get_client_ip(request)
            user.last_login = timezone.now()
            user.save()
            
            # Создать JWT токены
            refresh = RefreshToken.for_user(user)
            
            response_data = {
                'refresh': str(refresh),
                'access': str(refresh.access_token),
                'user': self.get_user_data(user)
            }
            
            return Response(response_data)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def get_client_ip(self, request):
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')
        return ip
    
    def get_user_data(self, user):
        """Получить данные пользователя для ответа"""
        user_data = {
            'id': user.id,
            'username': user.username,
            'email': user.email,
            'phone': user.phone,
            'user_type': user.user_type,
            'first_name': user.first_name,
            'last_name': user.last_name,
            'avatar_url': user.avatar_url,
        }
        
        # Добавить профиль в зависимости от типа
        if user.user_type == 'client' and hasattr(user, 'client_profile'):
            user_data['client_id'] = user.client_profile.id
        elif user.is_staff and hasattr(user, 'staff_profile'):
            user_data['staff_id'] = user.staff_profile.id
            user_data['role'] = user.staff_profile.network_role
            
        return user_data

class StaffRegisterView(generics.CreateAPIView):
    """Регистрация сотрудника (только для админов/менеджеров)"""
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = StaffRegisterSerializer
    
    def post(self, request, *args, **kwargs):
        # Проверить права
        if not (request.user.is_superuser or 
                (hasattr(request.user, 'staff_profile') and 
                 request.user.staff_profile.network_role in ['admin', 'manager'])):
            return Response(
                {'error': 'Недостаточно прав для создания учетных записей сотрудников'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        return super().post(request, *args, **kwargs)

class UserProfileView(generics.RetrieveUpdateAPIView):
    """Просмотр и обновление профиля пользователя"""
    serializer_class = UserProfileSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_object(self):
        return self.request.user
    
    def get_serializer_class(self):
        return UserProfileSerializer

class ChangePasswordView(APIView):
    """Смена пароля"""
    permission_classes = [permissions.IsAuthenticated]
    
    def post(self, request):
        serializer = ChangePasswordSerializer(data=request.data)
        if serializer.is_valid():
            user = request.user
            
            # Проверить старый пароль
            if not user.check_password(serializer.validated_data['old_password']):
                return Response(
                    {'old_password': 'Неверный текущий пароль'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            # Установить новый пароль
            user.set_password(serializer.validated_data['new_password'])
            user.password_changed_at = timezone.now()
            user.must_change_password = False
            user.save()
            
            # # Инвалидировать все существующие токены
            # self.invalidate_user_tokens(user)
            
            # Создать новые токены
            refresh = RefreshToken.for_user(user)
            
            return Response({
                'message': 'Пароль успешно изменен',
                'refresh': str(refresh),
                'access': str(refresh.access_token)
            })
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    # def invalidate_user_tokens(self, user):
    #     """Инвалидировать все JWT токены пользователя"""
    #     for token in OutstandingToken.objects.filter(user=user):
    #         BlacklistedToken.objects.get_or_create(token=token)

class LogoutView(APIView):
    """Выход из системы"""
    permission_classes = [permissions.IsAuthenticated]
    
    def post(self, request):
        try:
            refresh_token = request.data.get("refresh")
            if refresh_token:
                token = RefreshToken(refresh_token)
                token.blacklist()
            
            # Также можно добавить токен в черный список через базу данных
            # Это более надежно, если нужно инвалидировать все сессии
            
            return Response({
                'message': 'Успешный выход из системы'
            }, status=status.HTTP_205_RESET_CONTENT)
            
        except Exception as e:
            return Response({
                'error': 'Не удалось выйти из системы'
            }, status=status.HTTP_400_BAD_REQUEST)

class UserListView(generics.ListAPIView):
    """Список пользователей (только для админов)"""
    serializer_class = UserProfileSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        # Только суперпользователи и админы могут видеть список
        user = self.request.user
        if user.is_superuser or (hasattr(user, 'staff_profile') and 
                                 user.staff_profile.network_role == 'admin'):
            return User.objects.all()
        return User.objects.none()
    
    def get_serializer_class(self):
        # Возвращаем разные сериализаторы в зависимости от прав
        user = self.request.user
        if user.is_superuser:
            from .serializers import AdminUserSerializer
            return AdminUserSerializer
        return super().get_serializer_class()
