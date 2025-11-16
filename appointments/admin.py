from django.contrib import admin
from .models import Appointment


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('appointment_number', 'patient', 'doctor', 'service', 'date', 'time_slot', 'status', 'booking_source')
    search_fields = ('appointment_number', 'patient__username', 'doctor__username', 'patient__email')
    list_filter = ('status', 'booking_source', 'date', 'doctor')
    readonly_fields = ('appointment_number', 'created_at', 'updated_at')
    
    fieldsets = (
        ('Appointment Details', {
            'fields': ('appointment_number', 'patient', 'doctor', 'service', 'date', 'time_slot')
        }),
        ('Status', {
            'fields': ('status', 'booking_source')
        }),
        ('Notes', {
            'fields': ('consultation_notes', 'prescription')
        }),
        ('Metadata', {
            'fields': ('created_by', 'created_at', 'updated_at')
        }),
    )
