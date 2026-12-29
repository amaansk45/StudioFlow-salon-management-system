from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Service, StaffProfile, Appointment

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (("StudioFlow role", {"fields": ("role",)}),)
    add_fieldsets = UserAdmin.add_fieldsets + (("StudioFlow role", {"fields": ("role",)}),)
    list_display = ("username", "email", "first_name", "last_name", "role", "is_active")
    list_filter = ("role", "is_active")

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("name", "price", "duration_minutes", "is_active")
    list_filter = ("is_active",)
    search_fields = ("name", "description")

@admin.register(StaffProfile)
class StaffProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "designation", "experience_years", "working_days", "start_time", "end_time", "is_available")
    list_filter = ("is_available",)

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ("customer", "service", "staff", "appointment_date", "appointment_time", "status")
    list_filter = ("status", "appointment_date", "service")
    search_fields = ("customer__username", "service__name")
