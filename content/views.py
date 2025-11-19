from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
from django.template.loader import render_to_string
from django.core.mail import send_mail
from django.conf import settings
from django.views.generic import TemplateView
from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from services.models import Service
from accounts.models import User
from appointments.models import Appointment
from patients.models import Patient
from .models import Gallery, ContactMessage, Notification
from .serializers import ContactMessageSerializer, NotificationSerializer
from .email_utils import send_contact_auto_reply, send_contact_notification_email


class HomeView(TemplateView):
    template_name = 'home.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Get active services
        context['services'] = Service.objects.filter(is_active=True)[:6]
        
        # Get doctors
        context['doctors'] = User.objects.filter(role='doctor', is_active=True)[:4]
        
        # Get statistics
        context['stats'] = {
            'doctors': User.objects.filter(role='doctor', is_active=True).count(),
            'services': Service.objects.filter(is_active=True).count(),
            'patients': User.objects.filter(role='patient', is_active=True).count(),
            'appointments': Appointment.objects.count(),
        }
        
        return context


def home(request):
    """Home page view"""
    from .models import PageSection
    
    services = Service.objects.filter(is_active=True)[:6]
    doctors = User.objects.filter(role='doctor', is_active=True)[:4]
    
    stats = {
        'doctors': User.objects.filter(role='doctor', is_active=True).count(),
        'services': Service.objects.filter(is_active=True).count(),
        'patients': User.objects.filter(role='patient', is_active=True).count(),
        'appointments': Appointment.objects.count(),
    }
    
    # Get page sections for home page
    page_sections = PageSection.objects.filter(
        page_name='home',
        is_active=True
    ).order_by('order')
    
    context = {
        'services': services,
        'doctors': doctors,
        'stats': stats,
        'page_sections': page_sections,
    }
    
    return render(request, 'home.html', context)


def about(request):
    """About page view"""
    from .models import PageSection
    
    stats = {
        'doctors': User.objects.filter(role='doctor').count(),
        'services': Service.objects.filter(is_active=True).count(),
        'patients': Patient.objects.count(),
        'appointments': Appointment.objects.count()
    }
    
    # Get page sections for about page
    page_sections = PageSection.objects.filter(
        page_name='about',
        is_active=True
    ).order_by('order')
    
    return render(request, 'about.html', {
        'stats': stats,
        'page_sections': page_sections
    })


def services_view(request):
    """Services page view"""
    services = Service.objects.filter(is_active=True)
    return render(request, 'services.html', {'services': services})


def doctors_view(request):
    """Doctors page view"""
    doctors = User.objects.filter(role='doctor')
    return render(request, 'doctors.html', {'doctors': doctors})


def gallery_view(request):
    """Gallery page view"""
    gallery_images = Gallery.objects.filter(is_active=True).order_by('-upload_date')
    return render(request, 'gallery.html', {'gallery_images': gallery_images})


def contact_view(request):
    """Contact page view"""
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        
        # Here you would normally send an email or save to database
        # For now, just show success message
        messages.success(request, 'Your message has been sent successfully!')
        return redirect('contact')
    
    return render(request, 'contact.html')


def login_view(request):
    """Login view"""
    if request.user.is_authenticated:
        # Redirect based on role
        if request.user.is_admin():
            return redirect('admin_dashboard')
        elif request.user.is_doctor():
            return redirect('doctor_dashboard')
        elif request.user.is_receptionist():
            return redirect('receptionist_dashboard')
        elif request.user.is_patient():
            return redirect('patient_dashboard')
        else:
            return redirect('home')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        remember = request.POST.get('remember')
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            
            # Set session expiry
            if not remember:
                request.session.set_expiry(0)  # Session expires on browser close
            
            messages.success(request, f'Welcome back, {user.get_full_name()}!')
            
            # Redirect based on role
            if user.is_admin():
                return redirect('admin_dashboard')
            elif user.is_doctor():
                return redirect('doctor_dashboard')
            elif user.is_receptionist():
                return redirect('receptionist_dashboard')
            elif user.is_patient():
                return redirect('patient_dashboard')
            else:
                return redirect('home')
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'auth/login.html')


def register_view(request):
    """Register view - For patient registration"""
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        phone = request.POST.get('phone')
        date_of_birth = request.POST.get('date_of_birth')
        
        # Validation
        if password != password2:
            messages.error(request, 'Passwords do not match.')
            return render(request, 'auth/register.html')
        
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
            return render(request, 'auth/register.html')
        
        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists.')
            return render(request, 'auth/register.html')
        
        try:
            # Create user account
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password,
                first_name=first_name,
                last_name=last_name,
                role='patient'
            )
            
            # Create patient profile
            patient = Patient.objects.create(
                user=user,
                phone_number=phone,
                date_of_birth=date_of_birth
            )
            
            messages.success(request, 'Registration successful! You can now login.')
            return redirect('login')
        except Exception as e:
            messages.error(request, f'Registration failed: {str(e)}')
    
    return render(request, 'auth/register.html')


def logout_view(request):
    """Logout view"""
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('home')


def forgot_password_view(request):
    """Forgot password view - Send reset email"""
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        email = request.POST.get('email')
        
        try:
            user = User.objects.get(email=email)
            
            # Generate password reset token
            token = default_token_generator.make_token(user)
            uid = urlsafe_base64_encode(force_bytes(user.pk))
            
            # Build reset link
            reset_link = request.build_absolute_uri(
                f'/auth/reset-password/{uid}/{token}/'
            )
            
            # Send email (if email backend is configured)
            try:
                subject = 'Password Reset Request - Hospital Management System'
                message = f'''
Hi {user.get_full_name()},

You requested to reset your password. Click the link below to reset:

{reset_link}

This link will expire in 24 hours.

If you didn't request this, please ignore this email.

Best regards,
Hospital Management Team
'''
                send_mail(
                    subject,
                    message,
                    settings.DEFAULT_FROM_EMAIL,
                    [email],
                    fail_silently=True,
                )
                messages.success(request, 'Password reset link has been sent to your email.')
            except Exception as e:
                # If email fails, still show the link for development
                messages.warning(
                    request, 
                    f'Email system not configured. Reset link: {reset_link}'
                )
            
        except User.DoesNotExist:
            # Don't reveal if email exists or not (security best practice)
            messages.success(request, 'If that email exists, a reset link has been sent.')
        
        return redirect('login')
    
    return render(request, 'auth/forgot_password.html')


def reset_password_view(request, uidb64, token):
    """Reset password view - Verify token and reset password"""
    if request.user.is_authenticated:
        return redirect('home')
    
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        user = User.objects.get(pk=uid)
    except (TypeError, ValueError, OverflowError, User.DoesNotExist):
        user = None
    
    # Verify token
    if user is not None and default_token_generator.check_token(user, token):
        if request.method == 'POST':
            password = request.POST.get('password')
            password2 = request.POST.get('password2')
            
            if password != password2:
                messages.error(request, 'Passwords do not match.')
                return render(request, 'auth/reset_password.html', {'validlink': True})
            
            if len(password) < 8:
                messages.error(request, 'Password must be at least 8 characters long.')
                return render(request, 'auth/reset_password.html', {'validlink': True})
            
            # Set new password
            user.set_password(password)
            user.save()
            
            messages.success(request, 'Your password has been reset successfully! Please login.')
            return redirect('login')
        
        return render(request, 'auth/reset_password.html', {'validlink': True})
    else:
        messages.error(request, 'Invalid or expired password reset link.')
        return render(request, 'auth/reset_password.html', {'validlink': False})


# API ViewSets

class ContactMessageViewSet(viewsets.ModelViewSet):
    """
    API endpoint for contact form submissions
    """
    queryset = ContactMessage.objects.all()
    serializer_class = ContactMessageSerializer
    permission_classes = [permissions.AllowAny]  # Allow public access for form submission
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        contact_message = serializer.save()
        
        # Send auto-reply to user
        try:
            send_contact_auto_reply(contact_message)
        except Exception as e:
            print(f"Error sending auto-reply: {e}")
        
        # Send notification email to admin
        try:
            send_contact_notification_email(contact_message)
        except Exception as e:
            print(f"Error sending notification email: {e}")
        
        # Create dashboard notification for admin and receptionist
        try:
            Notification.objects.create(
                notification_type='contact',
                title=f'New Contact Message from {contact_message.name}',
                message=f'Subject: {contact_message.subject}',
                link=f'/admin/content/contactmessage/{contact_message.id}/change/',
                for_admin=True,
                for_receptionist=True
            )
        except Exception as e:
            print(f"Error creating notification: {e}")
        
        headers = self.get_success_headers(serializer.data)
        return Response(
            {
                'success': True,
                'message': 'Thank you for contacting us! We will get back to you soon.',
                'data': serializer.data
            },
            status=status.HTTP_201_CREATED,
            headers=headers
        )
    
    @action(detail=True, methods=['post'], permission_classes=[permissions.IsAuthenticated])
    def mark_as_read(self, request, pk=None):
        """Mark contact message as read"""
        contact_message = self.get_object()
        contact_message.mark_as_read()
        return Response({'status': 'marked as read'})


class NotificationViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API endpoint for notifications (read-only)
    """
    serializer_class = NotificationSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        """Filter notifications based on user role"""
        user = self.request.user
        
        if user.is_admin():
            return Notification.objects.filter(for_admin=True)
        elif user.is_doctor():
            return Notification.objects.filter(for_doctor=True)
        elif user.is_receptionist():
            return Notification.objects.filter(for_receptionist=True)
        
        return Notification.objects.none()
    
    @action(detail=False, methods=['get'])
    def unread_count(self, request):
        """Get count of unread notifications"""
        count = self.get_queryset().filter(is_read=False).count()
        return Response({'count': count})
    
    @action(detail=True, methods=['post'])
    def mark_as_read(self, request, pk=None):
        """Mark notification as read"""
        notification = self.get_object()
        notification.mark_as_read()
        return Response({'status': 'marked as read'})
    
    @action(detail=False, methods=['post'])
    def mark_all_as_read(self, request):
        """Mark all notifications as read"""
        self.get_queryset().filter(is_read=False).update(is_read=True)
        return Response({'status': 'all notifications marked as read'})
