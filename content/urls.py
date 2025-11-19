from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    home, about, services_view, doctors_view, 
    gallery_view, contact_view, login_view, 
    register_view, logout_view, forgot_password_view,
    reset_password_view, ContactMessageViewSet, NotificationViewSet
)
from .dashboard_views import admin_dashboard, doctor_dashboard, receptionist_dashboard, patient_dashboard

# API Router
router = DefaultRouter()
router.register(r'contact-messages', ContactMessageViewSet, basename='contact-message')
router.register(r'notifications', NotificationViewSet, basename='notification')

urlpatterns = [
    path('', home, name='home'),
    path('about/', about, name='about'),
    path('services/', services_view, name='services'),
    path('doctors/', doctors_view, name='doctors'),
    path('gallery/', gallery_view, name='gallery'),
    path('contact/', contact_view, name='contact'),
    
    # Authentication URLs
    path('auth/login/', login_view, name='login'),
    path('auth/register/', register_view, name='register'),
    path('auth/logout/', logout_view, name='logout'),
    path('auth/forgot-password/', forgot_password_view, name='forgot_password'),
    path('auth/reset-password/<uidb64>/<token>/', reset_password_view, name='reset_password'),
    
    # Dashboard URLs
    path('dashboard/admin/', admin_dashboard, name='admin_dashboard'),
    path('dashboard/doctor/', doctor_dashboard, name='doctor_dashboard'),
    path('dashboard/receptionist/', receptionist_dashboard, name='receptionist_dashboard'),
    path('dashboard/patient/', patient_dashboard, name='patient_dashboard'),
    
    # API URLs
    path('api/', include(router.urls)),
]
