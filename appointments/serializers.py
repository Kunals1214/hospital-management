from rest_framework import serializers
from .models import Appointment
from accounts.models import User
from services.models import Service


class AppointmentSerializer(serializers.ModelSerializer):
    patient_name = serializers.CharField(write_only=True, required=False)
    patient_email = serializers.EmailField(write_only=True, required=False)
    patient_phone = serializers.CharField(write_only=True, required=False)
    
    class Meta:
        model = Appointment
        fields = '__all__'
        read_only_fields = ['appointment_number', 'created_at', 'updated_at']
    
    def create(self, validated_data):
        # Extract patient info if provided
        patient_name = validated_data.pop('patient_name', None)
        patient_email = validated_data.pop('patient_email', None)
        patient_phone = validated_data.pop('patient_phone', None)
        
        # If no patient user, this is a walk-in/guest booking
        if not validated_data.get('patient') and patient_name:
            validated_data['consultation_notes'] = f"Walk-in patient: {patient_name}, Email: {patient_email}, Phone: {patient_phone}"
        
        return super().create(validated_data)


class AppointmentListSerializer(serializers.ModelSerializer):
    patient_name = serializers.SerializerMethodField()
    doctor_name = serializers.SerializerMethodField()
    service_name = serializers.SerializerMethodField()
    
    class Meta:
        model = Appointment
        fields = ['id', 'appointment_number', 'patient_name', 'doctor_name', 'service_name', 
                  'date', 'time_slot', 'status', 'booking_source', 'created_at']
    
    def get_patient_name(self, obj):
        return obj.patient.get_full_name() if obj.patient else 'Guest'
    
    def get_doctor_name(self, obj):
        return obj.doctor.get_full_name() if obj.doctor else 'Not assigned'
    
    def get_service_name(self, obj):
        return obj.service.name if obj.service else 'N/A'
