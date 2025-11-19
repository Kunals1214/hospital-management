from django.core.management.base import BaseCommand
from accounts.models import User
from services.models import Service
from appointments.models import Appointment
from django.utils import timezone
from datetime import timedelta


class Command(BaseCommand):
    help = 'Populate database with sample data'

    def handle(self, *args, **kwargs):
        self.stdout.write('Creating sample data...')
        
        # Create doctors
        doctors_data = [
            {'username': 'dr_smith', 'first_name': 'John', 'last_name': 'Smith', 'email': 'dr.smith@hospital.com'},
            {'username': 'dr_johnson', 'first_name': 'Sarah', 'last_name': 'Johnson', 'email': 'dr.johnson@hospital.com'},
            {'username': 'dr_williams', 'first_name': 'Michael', 'last_name': 'Williams', 'email': 'dr.williams@hospital.com'},
            {'username': 'dr_brown', 'first_name': 'Emily', 'last_name': 'Brown', 'email': 'dr.brown@hospital.com'},
        ]
        
        doctors = []
        for data in doctors_data:
            doctor, created = User.objects.get_or_create(
                username=data['username'],
                defaults={
                    **data,
                    'role': 'doctor',
                    'phone': '+1234567890'
                }
            )
            if created:
                doctor.set_password('password123')
                doctor.save()
                self.stdout.write(self.style.SUCCESS(f'Created doctor: {doctor.username}'))
            doctors.append(doctor)
        
        # Create services
        services_data = [
            {
                'name': 'General Consultation',
                'slug': 'general-consultation',
                'description': 'Comprehensive medical consultation with experienced physicians',
                'category': 'General Medicine',
                'price': 100.00,
                'duration': 30
            },
            {
                'name': 'Cardiology Checkup',
                'slug': 'cardiology-checkup',
                'description': 'Heart health assessment and cardiovascular examination',
                'category': 'Cardiology',
                'price': 200.00,
                'duration': 45
            },
            {
                'name': 'Orthopedic Consultation',
                'slug': 'orthopedic-consultation',
                'description': 'Bone and joint specialist consultation',
                'category': 'Orthopedics',
                'price': 150.00,
                'duration': 40
            },
            {
                'name': 'Pediatric Care',
                'slug': 'pediatric-care',
                'description': 'Child healthcare and wellness examination',
                'category': 'Pediatrics',
                'price': 120.00,
                'duration': 30
            },
            {
                'name': 'Dermatology Consultation',
                'slug': 'dermatology-consultation',
                'description': 'Skin care and treatment consultation',
                'category': 'Dermatology',
                'price': 130.00,
                'duration': 35
            },
            {
                'name': 'Dental Checkup',
                'slug': 'dental-checkup',
                'description': 'Comprehensive dental examination and cleaning',
                'category': 'Dentistry',
                'price': 90.00,
                'duration': 40
            },
        ]
        
        services = []
        for data in services_data:
            service, created = Service.objects.get_or_create(
                slug=data['slug'],
                defaults=data
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created service: {service.name}'))
            services.append(service)
        
        # Create a receptionist
        receptionist, created = User.objects.get_or_create(
            username='receptionist',
            defaults={
                'first_name': 'Jane',
                'last_name': 'Doe',
                'email': 'receptionist@hospital.com',
                'role': 'receptionist',
                'phone': '+1234567891'
            }
        )
        if created:
            receptionist.set_password('password123')
            receptionist.save()
            self.stdout.write(self.style.SUCCESS('Created receptionist'))
        
        # Create sample patients
        patients_data = [
            {'username': 'patient1', 'first_name': 'Alice', 'last_name': 'Anderson', 'email': 'alice@example.com'},
            {'username': 'patient2', 'first_name': 'Bob', 'last_name': 'Baker', 'email': 'bob@example.com'},
            {'username': 'patient3', 'first_name': 'Carol', 'last_name': 'Clark', 'email': 'carol@example.com'},
        ]
        
        patients = []
        for data in patients_data:
            patient, created = User.objects.get_or_create(
                username=data['username'],
                defaults={
                    **data,
                    'role': 'patient',
                    'phone': '+1987654321'
                }
            )
            if created:
                patient.set_password('password123')
                patient.save()
                self.stdout.write(self.style.SUCCESS(f'Created patient: {patient.username}'))
            patients.append(patient)
        
        self.stdout.write(self.style.SUCCESS('Sample data created successfully!'))
        self.stdout.write(self.style.SUCCESS(f'Total Doctors: {len(doctors)}'))
        self.stdout.write(self.style.SUCCESS(f'Total Services: {len(services)}'))
        self.stdout.write(self.style.SUCCESS(f'Total Patients: {len(patients)}'))
        self.stdout.write(self.style.WARNING('\\nTest credentials:'))
        self.stdout.write('  Doctor: dr_smith / password123')
        self.stdout.write('  Receptionist: receptionist / password123')
        self.stdout.write('  Patient: patient1 / password123')
