from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    model = CustomUser

    list_display = (
        'username', 'email', 'user_type',
        'is_staff', 'is_superuser', 'is_active'
    )

    list_filter = ('user_type', 'is_staff', 'is_superuser')

    fieldsets = UserAdmin.fieldsets + (
        ('Дополнительная информация', {
            'fields': (
                'user_type',
                'phone',
                'date_of_birth',
                'avatar_url',
            )
        }),
    )
