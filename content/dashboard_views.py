from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.db.models import Count, Sum, Q
from django.utils import timezone
from datetime import timedelta
from accounts.models import User
from appointments.models import Appointment
from services.models import Service
from patients.models import Patient
from billing.models import Invoice
from content.models import Gallery, PageSection
import json


def is_admin(user):
    return user.is_authenticated and user.is_admin()


def is_doctor(user):
    return user.is_authenticated and user.is_doctor()


def is_receptionist(user):
    return user.is_authenticated and user.is_receptionist()


def is_patient(user):
    return user.is_authenticated and user.is_patient()


@login_required
@user_passes_test(is_admin)
def admin_dashboard(request):
    """Modern admin dashboard with analytics"""
    
    # Date ranges
    today = timezone.now().date()
    last_30_days = today - timedelta(days=30)
    last_7_days = today - timedelta(days=7)
    
    # Key metrics
    total_patients = Patient.objects.count()
    total_doctors = User.objects.filter(role='doctor').count()
    total_appointments = Appointment.objects.count()
    pending_appointments = Appointment.objects.filter(status='pending').count()
    
    # Revenue calculations
    total_revenue = Invoice.objects.filter(payment_status='paid').aggregate(Sum('total_amount'))['total_amount__sum'] or 0
    monthly_revenue = Invoice.objects.filter(
        payment_status='paid',
        created_at__gte=last_30_days
    ).aggregate(Sum('total_amount'))['total_amount__sum'] or 0
    
    # Growth metrics
    new_patients_this_month = Patient.objects.filter(registration_date__gte=last_30_days).count()
    appointments_this_month = Appointment.objects.filter(created_at__gte=last_30_days).count()
    
    # Appointment statistics by status
    appointment_stats = Appointment.objects.values('status').annotate(count=Count('id'))
    appointment_status_data = {stat['status']: stat['count'] for stat in appointment_stats}
    
    # Recent appointments
    recent_appointments = Appointment.objects.select_related(
        'patient', 'doctor', 'service'
    ).order_by('-created_at')[:10]
    
    # Get all data for management sections
    patients = Patient.objects.select_related('user').order_by('-registration_date')[:50]
    doctors = User.objects.filter(role='doctor').order_by('first_name')
    services = Service.objects.filter(is_active=True).order_by('name')
    invoices = Invoice.objects.select_related('patient').order_by('-created_at')[:20]
    users = User.objects.all().order_by('-date_joined')[:50]
    
    # Gallery and Page Sections
    gallery_images = Gallery.objects.all().order_by('-upload_date')[:50]
    page_sections = PageSection.objects.all().order_by('page_name', 'order')[:50]
    
    # Top services
    top_services = Service.objects.annotate(
        appointment_count=Count('appointment')
    ).order_by('-appointment_count')[:5]
    
    # Monthly appointment trend (last 6 months)
    monthly_data = []
    for i in range(6, 0, -1):
        month_start = today - timedelta(days=30*i)
        month_end = today - timedelta(days=30*(i-1))
        count = Appointment.objects.filter(
            created_at__gte=month_start,
            created_at__lt=month_end
        ).count()
        monthly_data.append({
            'month': month_start.strftime('%b'),
            'count': count
        })
    
    # Daily appointments for this week
    daily_data = []
    for i in range(7):
        day = today - timedelta(days=6-i)
        count = Appointment.objects.filter(date=day).count()
        daily_data.append({
            'day': day.strftime('%a'),
            'count': count
        })
    
    context = {
        'total_patients': total_patients,
        'total_doctors': total_doctors,
        'total_appointments': total_appointments,
        'pending_appointments': pending_appointments,
        'total_revenue': total_revenue,
        'monthly_revenue': monthly_revenue,
        'new_patients_this_month': new_patients_this_month,
        'appointments_this_month': appointments_this_month,
        'appointment_status_data': json.dumps(appointment_status_data),
        'recent_appointments': recent_appointments,
        'top_services': top_services,
        'monthly_data': json.dumps(monthly_data),
        'daily_data': json.dumps(daily_data),
        # Management data
        'patients': patients,
        'doctors': doctors,
        'services': services,
        'invoices': invoices,
        'users': users,
        # Gallery and Page Sections
        'gallery_images': gallery_images,
        'page_sections': page_sections,
    }
    
    return render(request, 'dashboard/admin_dashboard.html', context)


@login_required
@user_passes_test(is_doctor)
def doctor_dashboard(request):
    """Doctor dashboard with appointments and patients"""
    
    today = timezone.now().date()
    
    # Today's appointments
    todays_appointments = Appointment.objects.filter(
        doctor=request.user,
        date=today
    ).select_related('patient', 'service').order_by('time_slot')
    
    # Upcoming appointments
    upcoming_appointments = Appointment.objects.filter(
        doctor=request.user,
        date__gt=today,
        status__in=['pending', 'confirmed']
    ).select_related('patient', 'service').order_by('date', 'time_slot')[:10]
    
    # Statistics
    total_patients = Appointment.objects.filter(
        doctor=request.user
    ).values('patient').distinct().count()
    
    pending_count = Appointment.objects.filter(
        doctor=request.user,
        status='pending'
    ).count()
    
    completed_today = Appointment.objects.filter(
        doctor=request.user,
        date=today,
        status='completed'
    ).count()
    
    context = {
        'todays_appointments': todays_appointments,
        'upcoming_appointments': upcoming_appointments,
        'total_patients': total_patients,
        'pending_count': pending_count,
        'completed_today': completed_today,
    }
    
    return render(request, 'dashboard/doctor_dashboard.html', context)


@login_required
@user_passes_test(is_receptionist)
def receptionist_dashboard(request):
    """Receptionist dashboard for booking and patient management"""
    
    today = timezone.now().date()
    
    # Today's appointments
    todays_appointments = Appointment.objects.filter(
        date=today
    ).select_related('patient', 'doctor', 'service').order_by('time_slot')
    
    # Pending appointments
    pending_appointments = Appointment.objects.filter(
        status='pending'
    ).select_related('patient', 'doctor', 'service').order_by('date', 'time_slot')[:15]
    
    # Available doctors
    doctors = User.objects.filter(role='doctor', is_active=True)
    
    # Active services
    services = Service.objects.filter(is_active=True)
    
    # Recent patients
    recent_patients = Patient.objects.order_by('-registration_date')[:10]
    
    # Statistics
    appointments_today = todays_appointments.count()
    pending_count = pending_appointments.count()
    total_patients = Patient.objects.count()
    
    context = {
        'todays_appointments': todays_appointments,
        'pending_appointments': pending_appointments,
        'doctors': doctors,
        'services': services,
        'recent_patients': recent_patients,
        'appointments_today': appointments_today,
        'pending_count': pending_count,
        'total_patients': total_patients,
        'all_appointments': todays_appointments,
        'patients': recent_patients,
        'confirmed_count': todays_appointments.filter(status='confirmed').count(),
        'completed_count': todays_appointments.filter(status='completed').count(),
        'in_progress_count': todays_appointments.filter(status='in_progress').count(),
    }
    
    return render(request, 'dashboard/receptionist_dashboard.html', context)


@login_required
@user_passes_test(is_patient)
def patient_dashboard(request):
    """Patient dashboard for viewing appointments and medical records"""
    
    # Get patient profile
    try:
        patient = Patient.objects.get(user=request.user)
    except Patient.DoesNotExist:
        messages.error(request, 'Patient profile not found. Please contact support.')
        return redirect('home')
    
    today = timezone.now().date()
    
    # Patient's appointments
    all_appointments = Appointment.objects.filter(
        patient=patient
    ).select_related('doctor', 'service').order_by('-date', '-time_slot')
    
    # Upcoming appointments
    upcoming_appointments = all_appointments.filter(
        date__gte=today,
        status__in=['pending', 'confirmed']
    ).order_by('date', 'time_slot')
    
    # Past appointments
    past_appointments = all_appointments.filter(
        Q(date__lt=today) | Q(status__in=['completed', 'cancelled'])
    ).order_by('-date', '-time_slot')[:10]
    
    # Patient's invoices
    invoices = Invoice.objects.filter(
        patient=patient
    ).order_by('-created_at')[:10]
    
    # Statistics
    total_appointments = all_appointments.count()
    upcoming_count = upcoming_appointments.count()
    completed_appointments = all_appointments.filter(status='completed').count()
    pending_payments = invoices.filter(payment_status='pending').count()
    total_paid = invoices.filter(payment_status='paid').aggregate(Sum('total_amount'))['total_amount__sum'] or 0
    total_pending = invoices.filter(payment_status='pending').aggregate(Sum('total_amount'))['total_amount__sum'] or 0
    
    # Available services for booking
    services = Service.objects.filter(is_active=True)
    
    # Available doctors
    doctors = User.objects.filter(role='doctor', is_active=True)
    
    context = {
        'patient': patient,
        'upcoming_appointments': upcoming_appointments,
        'past_appointments': past_appointments,
        'invoices': invoices,
        'total_appointments': total_appointments,
        'upcoming_count': upcoming_count,
        'completed_appointments': completed_appointments,
        'pending_payments': pending_payments,
        'total_paid': total_paid,
        'total_pending': total_pending,
        'services': services,
        'doctors': doctors,
    }
    
    return render(request, 'dashboard/patient_dashboard.html', context)
