from django.contrib import admin
from django.utils.html import format_html
from .models import Staff, StaffSchedule

class StaffScheduleInline(admin.TabularInline):
    model = StaffSchedule
    extra = 0
    max_num = 5
    verbose_name_plural = 'Графики работы'
    fields = ('week_start', 'schedule')

@admin.register(Staff)
class StaffAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'employee_id', 'network_role', 'coffee_shop_name', 'shift', 
                   'employment_type', 'status', 'hire_date')
    list_filter = ('network_role', 'shift', 'status', 'employment_type', 'coffee_shop', 'hire_date')
    search_fields = ('name', 'surname', 'patronymic', 'employee_id', 'email', 'phone')
    ordering = ('surname', 'name')
    list_per_page = 30
    readonly_fields = ('employee_id', 'created_at', 'updated_at')
    inlines = [StaffScheduleInline]
    fieldsets = (
        ('Основная информация', {
            'fields': ('employee_id', 'name', 'surname', 'patronymic', 'user')
        }),
        ('Работа', {
            'fields': ('network_role', 'shift', 'coffee_shop', 'manages_shops')
        }),
        ('Контактная информация', {
            'fields': ('personal_phone', 'work_phone', 'email')
        }),
        ('Трудовая информация', {
            'fields': ('hire_date', 'employment_type', 'salary', 'hourly_rate')
        }),
        ('Статус', {
            'fields': ('status',)
        }),
        ('Метаданные', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def full_name(self, obj):
        return f"{obj.surname} {obj.name} {obj.patronymic}".strip()
    full_name.short_description = 'ФИО'
    
    def coffee_shop_name(self, obj):
        if obj.coffee_shop:
            return obj.coffee_shop.name
        return "Не назначена"
    coffee_shop_name.short_description = 'Кофейня'
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('coffee_shop', 'user')

@admin.register(StaffSchedule)
class StaffScheduleAdmin(admin.ModelAdmin):
    list_display = ('staff_name', 'week_start', 'schedule_summary')
    list_filter = ('week_start',)
    search_fields = ('staff__name', 'staff__surname')
    ordering = ('-week_start', 'staff__surname')
    
    def staff_name(self, obj):
        return f"{obj.staff.surname} {obj.staff.name}"
    staff_name.short_description = 'Сотрудник'
    
    def schedule_summary(self, obj):
        days = ['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday']
        working_days = []
        
        if obj.schedule:
            for day in days:
                day_data = obj.schedule.get(day, {})
                if day_data and day_data.get('shift'):
                    working_days.append(day[:3])
        
        return f"{len(working_days)} дней: {', '.join(working_days)}"
    schedule_summary.short_description = 'Рабочие дни'
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('staff')