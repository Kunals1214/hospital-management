import uuid
from django.db import models
from django.conf import settings


class Appointment(models.Model):
    STATUS_PENDING = 'pending'
    STATUS_CONFIRMED = 'confirmed'
    STATUS_COMPLETED = 'completed'
    STATUS_CANCELLED = 'cancelled'

    STATUS_CHOICES = [
        (STATUS_PENDING, 'Pending'),
        (STATUS_CONFIRMED, 'Confirmed'),
        (STATUS_COMPLETED, 'Completed'),
        (STATUS_CANCELLED, 'Cancelled'),
    ]

    BOOKING_ONLINE = 'online'
    BOOKING_PHONE = 'phone'
    BOOKING_WHATSAPP = 'whatsapp'
    BOOKING_WALKIN = 'walk-in'

    BOOKING_CHOICES = [
        (BOOKING_ONLINE, 'Online'),
        (BOOKING_PHONE, 'Phone'),
        (BOOKING_WHATSAPP, 'WhatsApp'),
        (BOOKING_WALKIN, 'Walk-in'),
    ]

    appointment_number = models.CharField(max_length=64, unique=True, default=uuid.uuid4)
    patient = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL, related_name='appointments')
    doctor = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL, related_name='doctor_appointments')
    service = models.ForeignKey('services.Service', on_delete=models.SET_NULL, null=True, blank=True)
    date = models.DateField()
    time_slot = models.TimeField()
    booking_source = models.CharField(max_length=20, choices=BOOKING_CHOICES, default=BOOKING_ONLINE)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_PENDING)
    consultation_notes = models.TextField(blank=True)
    prescription = models.TextField(blank=True)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL, related_name='created_appointments')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-date', '-time_slot']

    def __str__(self):
        return f"{self.appointment_number} - {self.patient or 'Guest'} - {self.date} {self.time_slot}"
