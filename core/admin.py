
from django.contrib import admin
from .models import Patient, Doctor, Appointment


# Patient Admin
@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'name',
        'age',
        'gender',
        'phone',
        'email',
        'created_at'
    )

    search_fields = ('name', 'phone', 'email')

    list_filter = ('gender', 'created_at')

    ordering = ('name',)

    list_per_page = 10


# Doctor Admin
@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'name',
        'specialization',
        'phone',
        'email'
    )

    search_fields = ('name', 'specialization', 'phone')

    list_filter = ('specialization',)

    ordering = ('name',)

    list_per_page = 10


# Appointment Admin
@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'patient',
        'doctor',
        'appointment_date',
        'appointment_time',
        'status'
    )

    search_fields = (
        'patient__name',
        'doctor__name',
        'reason'
    )

    list_filter = (
        'status',
        'appointment_date',
        'doctor'
    )

    date_hierarchy = 'appointment_date'

    list_select_related = ('patient', 'doctor')

    ordering = ('-appointment_date', '-appointment_time')

    list_per_page = 10


# Customize Admin Panel
admin.site.site_header = "Hospital Management System"
admin.site.site_title = "Hospital Admin"
admin.site.index_title = "Welcome to Hospital Management"


# Register your models here.
