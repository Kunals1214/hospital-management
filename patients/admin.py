from django.contrib import admin
from .models import Patient


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('patient_id', 'user', 'gender', 'is_first_time_patient')
    search_fields = ('patient_id', 'user__username')
