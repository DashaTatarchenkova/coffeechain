# backend/app/users/serializers.py
from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password
from django.contrib.auth import authenticate
from .models import CustomUser

class UserRegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, validators=[validate_password])
    password_confirm = serializers.CharField(write_only=True)
    user_type = serializers.ChoiceField(choices=CustomUser.USER_TYPE_CHOICES, default='client')
    
    class Meta:
        model = CustomUser
        fields = [
            'username', 'email', 'phone', 'password', 'password_confirm',
            'user_type', 'first_name', 'last_name', 'date_of_birth'
        ]
    
    def validate(self, data):
        if data.get('user_type') == 'admin':
            raise serializers.ValidationError(
                {'user_type': 'Регистрация администратора запрещена'}
            )

        if data['password'] != data['password_confirm']:
            raise serializers.ValidationError({'password_confirm': 'Пароли не совпадают'})
        
        # Проверить уникальность
        if CustomUser.objects.filter(email=data['email']).exists():
            raise serializers.ValidationError({'email': 'Email уже используется'})
        
        if data.get('phone') and CustomUser.objects.filter(phone=data['phone']).exists():
            raise serializers.ValidationError({'phone': 'Телефон уже используется'})
        
        if CustomUser.objects.filter(username=data['username']).exists():
            raise serializers.ValidationError({'username': 'Имя пользователя уже используется'})
        
        return data
    
    def create(self, validated_data):
        validated_data.pop('password_confirm')
        
        user = CustomUser.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            phone=validated_data.get('phone'),
            password=validated_data['password'],
            first_name=validated_data.get('first_name', ''),
            last_name=validated_data.get('last_name', ''),
            user_type=validated_data.get('user_type', 'client'),
            date_of_birth=validated_data.get('date_of_birth')
        )
        
        # Создать связанный профиль в зависимости от типа
        if user.user_type == 'client':
            from clients.models import Client
            Client.objects.create(
                user=user,
                name=f"{user.first_name} {user.last_name}".strip() or user.email,
                phone=user.phone,
                email=user.email
            )
        elif user.user_type in ['staff', 'admin', 'manager']:
            from staff.models import Staff
            Staff.objects.create(
                user=user,
                name=user.first_name,
                surname=user.last_name,
                network_role=user.user_type
            )
        
        return user

class UserLoginSerializer(serializers.Serializer):
    username = serializers.CharField()  # Может быть email, phone или username
    password = serializers.CharField(write_only=True)
    
    def validate(self, data):
        username = data.get('username')
        password = data.get('password')
        
        user = authenticate(username=username, password=password)
        
        if not user:
            raise serializers.ValidationError('Неверные учетные данные')
        
        if not user.is_active:
            raise serializers.ValidationError('Учетная запись неактивна')
        
        data['user'] = user
        return data

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = [
            'id', 'username', 'email', 'phone', 'user_type',
            'first_name', 'last_name', 'date_of_birth', 'avatar_url',
            'date_joined', 'last_login'
        ]
        read_only_fields = [
            'id', 'user_type',
            'date_joined', 'last_login'
        ]

class StaffRegisterSerializer(UserRegisterSerializer):
    """Специальный сериализатор для регистрации сотрудников"""
    staff_data = serializers.JSONField(write_only=True)  # Дополнительные данные сотрудника
    
    class Meta(UserRegisterSerializer.Meta):
        fields = UserRegisterSerializer.Meta.fields + ['staff_data']
    
    def create(self, validated_data):
        staff_data = validated_data.pop('staff_data', {})
        validated_data['user_type'] = 'staff'
        
        user = super().create(validated_data)
        
        # Создать профиль сотрудника
        if user.user_type == 'staff':
            from staff.models import Staff
            Staff.objects.create(
                user=user,
                name=user.first_name,
                surname=user.last_name,
                network_role=staff_data.get('network_role', 'staff'),
                coffee_shop_id=staff_data.get('coffee_shop_id'),
                shift=staff_data.get('shift', 'day')
            )
        
        return user

class ChangePasswordSerializer(serializers.Serializer):
    old_password = serializers.CharField(write_only=True, required=True)
    new_password = serializers.CharField(write_only=True, required=True, validators=[validate_password])
    confirm_password = serializers.CharField(write_only=True, required=True)
    
    def validate(self, data):
        if data['new_password'] != data['confirm_password']:
            raise serializers.ValidationError({'confirm_password': 'Пароли не совпадают'})
        return data

class AdminUserSerializer(serializers.ModelSerializer):
    """Сериализатор для администраторов (все поля)"""
    class Meta:
        model = CustomUser
        fields = '__all__'
        read_only_fields = ['id', 'password', 'last_login', 'date_joined']