from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Appointment
from .serializers import AppointmentSerializer, AppointmentListSerializer
from datetime import time
from content.email_utils import send_appointment_confirmation_email
from content.models import Notification


class IsAuthenticatedOrCreateOnly(permissions.BasePermission):
    """
    Allow unauthenticated users to create appointments (public booking)
    but require authentication for other operations
    """
    def has_permission(self, request, view):
        if request.method == 'POST':
            return True
        return request.user and request.user.is_authenticated


class AppointmentViewSet(viewsets.ModelViewSet):
    queryset = Appointment.objects.all().select_related('patient', 'doctor', 'service')
    permission_classes = [IsAuthenticatedOrCreateOnly]
    
    def get_serializer_class(self):
        if self.action == 'list':
            return AppointmentListSerializer
        return AppointmentSerializer
    
    def create(self, request, *args, **kwargs):
        data = request.data.copy()
        
        # Set default time slot if not provided
        if 'time_slot' not in data or not data['time_slot']:
            data['time_slot'] = '09:00:00'
        
        # Set booking source
        if 'booking_source' not in data:
            data['booking_source'] = 'online'
        
        serializer = self.get_serializer(data=data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        
        # Get the created appointment
        appointment = serializer.instance
        
        # Send confirmation email to patient
        try:
            send_appointment_confirmation_email(appointment)
        except Exception as e:
            print(f"Error sending appointment email: {e}")
        
        # Create notification for admin and receptionist
        try:
            Notification.objects.create(
                notification_type='appointment',
                title=f'New Appointment Booked',
                message=f'{appointment.patient.user.get_full_name()} has booked an appointment for {appointment.date}',
                link=f'/admin/appointments/appointment/{appointment.id}/change/',
                for_admin=True,
                for_receptionist=True
            )
        except Exception as e:
            print(f"Error creating notification: {e}")
        
        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)
    
    @action(detail=True, methods=['post'], permission_classes=[permissions.IsAuthenticated])
    def confirm(self, request, pk=None):
        """Confirm an appointment"""
        appointment = self.get_object()
        appointment.status = 'confirmed'
        appointment.save()
        
        # Create notification
        Notification.objects.create(
            notification_type='appointment',
            title='Appointment Confirmed',
            message=f'Appointment #{appointment.id} has been confirmed',
            link=f'/admin/appointments/appointment/{appointment.id}/change/',
            for_admin=True,
            for_doctor=True
        )
        
        serializer = self.get_serializer(appointment)
        return Response({'message': 'Appointment confirmed successfully', 'appointment': serializer.data})
    
    @action(detail=True, methods=['post'], permission_classes=[permissions.IsAuthenticated])
    def cancel(self, request, pk=None):
        """Cancel an appointment"""
        appointment = self.get_object()
        appointment.status = 'cancelled'
        appointment.save()
        
        # Create notification
        Notification.objects.create(
            notification_type='appointment',
            title='Appointment Cancelled',
            message=f'Appointment #{appointment.id} has been cancelled',
            link=f'/admin/appointments/appointment/{appointment.id}/change/',
            for_admin=True,
            for_doctor=True
        )
        
        serializer = self.get_serializer(appointment)
        return Response({'message': 'Appointment cancelled successfully', 'appointment': serializer.data})
    
    @action(detail=True, methods=['post'], permission_classes=[permissions.IsAuthenticated])
    def complete(self, request, pk=None):
        """Mark an appointment as completed"""
        appointment = self.get_object()
        appointment.status = 'completed'
        appointment.save()
        
        serializer = self.get_serializer(appointment)
        return Response({'message': 'Appointment marked as completed', 'appointment': serializer.data})
