from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.conf import settings
from django.utils.html import strip_tags


def send_appointment_confirmation_email(appointment):
    """
    Send appointment confirmation email to patient with hospital logo
    """
    subject = f'Appointment Confirmation - {appointment.date}'
    
    # Prepare context for email template
    context = {
        'patient_name': appointment.patient.user.get_full_name() or appointment.patient.user.username,
        'appointment_date': appointment.date.strftime('%B %d, %Y'),
        'appointment_time': appointment.time_slot.strftime('%I:%M %p'),
        'doctor_name': appointment.doctor.get_full_name() if appointment.doctor else 'To be assigned',
        'service_name': appointment.service.name if appointment.service else 'General Consultation',
        'appointment_id': appointment.id,
        'hospital_name': getattr(settings, 'HOSPITAL_NAME', 'Medical Center'),
        'hospital_address': getattr(settings, 'HOSPITAL_ADDRESS', ''),
        'hospital_phone': getattr(settings, 'HOSPITAL_PHONE', ''),
        'hospital_email': getattr(settings, 'HOSPITAL_EMAIL', settings.DEFAULT_FROM_EMAIL),
    }
    
    # Render HTML email
    html_content = render_to_string('emails/appointment_confirmation.html', context)
    text_content = strip_tags(html_content)
    
    # Create email
    email = EmailMultiAlternatives(
        subject=subject,
        body=text_content,
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=[appointment.patient.user.email]
    )
    
    email.attach_alternative(html_content, "text/html")
    
    try:
        email.send()
        return True
    except Exception as e:
        print(f"Error sending appointment email: {e}")
        return False


def send_contact_auto_reply(contact_message):
    """
    Send auto-reply to contact form submission
    """
    subject = f'Thank You for Contacting Us - {contact_message.subject}'
    
    context = {
        'name': contact_message.name,
        'subject': contact_message.subject,
        'hospital_name': getattr(settings, 'HOSPITAL_NAME', 'Medical Center'),
        'hospital_phone': getattr(settings, 'HOSPITAL_PHONE', ''),
        'hospital_email': getattr(settings, 'HOSPITAL_EMAIL', settings.DEFAULT_FROM_EMAIL),
    }
    
    html_content = render_to_string('emails/contact_auto_reply.html', context)
    text_content = strip_tags(html_content)
    
    email = EmailMultiAlternatives(
        subject=subject,
        body=text_content,
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=[contact_message.email]
    )
    
    email.attach_alternative(html_content, "text/html")
    
    try:
        email.send()
        return True
    except Exception as e:
        print(f"Error sending auto-reply: {e}")
        return False


def send_contact_notification_email(contact_message):
    """
    Send notification to admin/staff about new contact message
    """
    subject = f'New Contact Form Submission - {contact_message.subject}'
    
    context = {
        'name': contact_message.name,
        'email': contact_message.email,
        'phone': contact_message.phone,
        'subject': contact_message.subject,
        'message': contact_message.message,
        'created_at': contact_message.created_at,
        'admin_link': f"{settings.SITE_URL}/dashboard/admin",
    }
    
    html_content = render_to_string('emails/contact_notification.html', context)
    text_content = strip_tags(html_content)
    
    # Get admin emails
    admin_emails = getattr(settings, 'ADMIN_EMAILS', [settings.DEFAULT_FROM_EMAIL])
    
    email = EmailMultiAlternatives(
        subject=subject,
        body=text_content,
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=admin_emails
    )
    
    email.attach_alternative(html_content, "text/html")
    
    try:
        email.send()
        return True
    except Exception as e:
        print(f"Error sending notification email: {e}")
        return False
