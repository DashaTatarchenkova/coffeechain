# backend/app/users/backends.py
from django.contrib.auth.backends import ModelBackend
from django.contrib.auth import get_user_model
from django.db.models import Q

User = get_user_model()

class EmailOrPhoneBackend(ModelBackend):
    """Аутентификация по email или телефону"""
    
    def authenticate(self, request, username=None, password=None, **kwargs):
        try:
            # Искать по email или телефону
            user = User.objects.get(
                Q(email=username) | 
                Q(phone=username) | 
                Q(username=username)
            )
            
            if user.check_password(password):
                return user
                
        except User.DoesNotExist:
            return None
        
        return None
    
    def get_user(self, user_id):
        try:
            return User.objects.get(pk=user_id)
        except User.DoesNotExist:
            return None