from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, DoctorProfile, PatientProfile, Appointment

class CustomUserAdmin(UserAdmin):
    model = User
    list_display = ['username', 'email', 'role', 'is_staff']
    fieldsets = UserAdmin.fieldsets + (
        ('Role Info', {'fields': ('role',)}),
    )

class DoctorProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'specialty']

class PatientProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'date_of_birth', 'phone_number']

class AppointmentAdmin(admin.ModelAdmin):
    list_display = ['patient', 'doctor', 'date', 'time', 'status']
    list_filter = ['status', 'date']

admin.site.register(User, CustomUserAdmin)
admin.site.register(DoctorProfile, DoctorProfileAdmin)
admin.site.register(PatientProfile, PatientProfileAdmin)
admin.site.register(Appointment, AppointmentAdmin)
