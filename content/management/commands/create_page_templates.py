from django.core.management.base import BaseCommand
from content.models import PageSection


class Command(BaseCommand):
    help = 'Creates default page section templates'

    def handle(self, *args, **kwargs):
        templates = [
            # Home Page Sections
            {
                'page_name': 'home',
                'section_type': 'Hero',
                'template_choice': 'hero_banner',
                'order': 10,
                'is_active': True,
                'content': {
                    'title': 'Welcome to Our Clinic',
                    'subtitle': 'Providing Quality Healthcare Services',
                    'description': 'We are dedicated to providing exceptional medical care with compassion and expertise.',
                    'button_text': 'Book Appointment',
                    'button_link': '/book-appointment',
                    'background_image': 'assets/img/hero-bg.jpg'
                }
            },
            {
                'page_name': 'home',
                'section_type': 'Features',
                'template_choice': 'features_grid',
                'order': 20,
                'is_active': True,
                'content': {
                    'title': 'Why Choose Us',
                    'subtitle': 'Excellence in Healthcare',
                    'features': [
                        {
                            'icon': 'bi-heart-pulse',
                            'title': 'Expert Doctors',
                            'description': 'Highly qualified and experienced medical professionals'
                        },
                        {
                            'icon': 'bi-clock',
                            'title': '24/7 Service',
                            'description': 'Round-the-clock medical care and emergency services'
                        },
                        {
                            'icon': 'bi-shield-check',
                            'title': 'Modern Equipment',
                            'description': 'State-of-the-art medical technology and facilities'
                        },
                        {
                            'icon': 'bi-people',
                            'title': 'Patient Care',
                            'description': 'Personalized treatment plans for every patient'
                        }
                    ]
                }
            },
            {
                'page_name': 'home',
                'section_type': 'Services',
                'template_choice': 'services_list',
                'order': 30,
                'is_active': True,
                'content': {
                    'title': 'Our Medical Services',
                    'subtitle': 'Comprehensive Healthcare Solutions',
                    'description': 'We offer a wide range of medical services to meet all your healthcare needs.'
                }
            },
            {
                'page_name': 'home',
                'section_type': 'Testimonials',
                'template_choice': 'testimonials_carousel',
                'order': 40,
                'is_active': True,
                'content': {
                    'title': 'What Our Patients Say',
                    'subtitle': 'Real Stories from Real People',
                    'testimonials': [
                        {
                            'name': 'Sarah Johnson',
                            'role': 'Patient',
                            'image': 'assets/img/testimonials/testimonial-1.jpg',
                            'rating': 5,
                            'text': 'The care I received was outstanding. The doctors were attentive, professional, and genuinely concerned about my wellbeing. Highly recommended!'
                        },
                        {
                            'name': 'Michael Chen',
                            'role': 'Patient',
                            'image': 'assets/img/testimonials/testimonial-2.jpg',
                            'rating': 5,
                            'text': 'From the moment I walked in, I felt welcomed. The staff is amazing and the facilities are top-notch. Best medical experience I have ever had.'
                        },
                        {
                            'name': 'Emily Rodriguez',
                            'role': 'Patient',
                            'image': 'assets/img/testimonials/testimonial-3.jpg',
                            'rating': 5,
                            'text': 'Professional, caring, and efficient. The entire team made me feel comfortable and well-cared for during my treatment. Thank you!'
                        },
                        {
                            'name': 'David Thompson',
                            'role': 'Patient',
                            'image': 'assets/img/testimonials/testimonial-4.jpg',
                            'rating': 5,
                            'text': 'Exceptional service and care. The doctors took time to explain everything and answered all my questions. I could not ask for better healthcare.'
                        }
                    ]
                }
            },
            {
                'page_name': 'home',
                'section_type': 'Stats',
                'template_choice': 'statistics_counter',
                'order': 50,
                'is_active': True,
                'content': {
                    'title': 'Our Achievements',
                    'subtitle': 'Numbers That Speak',
                    'background_image': 'assets/img/stats-bg.jpg',
                    'stats': [
                        {
                            'icon': 'bi-people',
                            'number': '10000',
                            'suffix': '+',
                            'label': 'Happy Patients'
                        },
                        {
                            'icon': 'bi-hospital',
                            'number': '50',
                            'suffix': '+',
                            'label': 'Expert Doctors'
                        },
                        {
                            'icon': 'bi-award',
                            'number': '15',
                            'suffix': '+',
                            'label': 'Years Experience'
                        },
                        {
                            'icon': 'bi-heart-pulse',
                            'number': '24',
                            'suffix': '/7',
                            'label': 'Emergency Service'
                        }
                    ]
                }
            },
            {
                'page_name': 'home',
                'section_type': 'CTA',
                'template_choice': 'call_to_action',
                'order': 60,
                'is_active': True,
                'content': {
                    'title': 'Need Medical Attention?',
                    'subtitle': 'Book Your Appointment Today',
                    'description': 'Our team of expert healthcare professionals is ready to serve you. Schedule your appointment now and take the first step towards better health.',
                    'button_text': 'Book Appointment',
                    'button_link': '/book-appointment',
                    'secondary_button_text': 'Contact Us',
                    'secondary_button_link': '/contact',
                    'background_color': '#667eea'
                }
            },
            # About Page Sections
            {
                'page_name': 'about',
                'section_type': 'About',
                'template_choice': 'about_intro',
                'order': 10,
                'is_active': True,
                'content': {
                    'title': 'About Our Clinic',
                    'subtitle': 'Excellence in Healthcare',
                    'description': 'Founded with a mission to provide accessible, high-quality healthcare to our community. Our team of dedicated professionals works tirelessly to ensure the best possible outcomes for our patients.',
                    'image': 'assets/img/about.jpg',
                    'stats': [
                        {'number': '15+', 'label': 'Years of Service'},
                        {'number': '50+', 'label': 'Expert Doctors'},
                        {'number': '10000+', 'label': 'Happy Patients'},
                        {'number': '24/7', 'label': 'Emergency Care'}
                    ]
                }
            },
            {
                'page_name': 'about',
                'section_type': 'Mission',
                'template_choice': 'mission_vision',
                'order': 20,
                'is_active': True,
                'content': {
                    'mission': {
                        'title': 'Our Mission',
                        'text': 'To provide compassionate, high-quality healthcare services that improve the health and wellbeing of our community.',
                        'icon': 'bi-bullseye'
                    },
                    'vision': {
                        'title': 'Our Vision',
                        'text': 'To be the leading healthcare provider recognized for excellence in patient care, medical innovation, and community service.',
                        'icon': 'bi-eye'
                    },
                    'values': [
                        {'title': 'Compassion', 'icon': 'bi-heart'},
                        {'title': 'Excellence', 'icon': 'bi-star'},
                        {'title': 'Integrity', 'icon': 'bi-shield-check'},
                        {'title': 'Innovation', 'icon': 'bi-lightbulb'},
                        {'title': 'Patient-Centered', 'icon': 'bi-person-heart'}
                    ]
                }
            },
            {
                'page_name': 'about',
                'section_type': 'Team',
                'template_choice': 'team_intro',
                'order': 30,
                'is_active': True,
                'content': {
                    'title': 'Meet Our Team',
                    'subtitle': 'Expert Healthcare Professionals',
                    'description': 'Our team of highly skilled medical professionals is committed to providing you with the best care possible.'
                }
            },
            # Services Page
            {
                'page_name': 'services',
                'section_type': 'Header',
                'template_choice': 'page_header',
                'order': 10,
                'is_active': True,
                'content': {
                    'title': 'Our Services',
                    'subtitle': 'Comprehensive Medical Care',
                    'description': 'We provide a full spectrum of medical services tailored to meet your healthcare needs.'
                }
            },
            # Contact Page
            {
                'page_name': 'contact',
                'section_type': 'Contact Info',
                'template_choice': 'contact_details',
                'order': 10,
                'is_active': True,
                'content': {
                    'title': 'Get In Touch',
                    'description': 'We are here to help. Contact us for appointments or inquiries.',
                    'address': '123 Medical Center Drive, City, State 12345',
                    'phone': '+1 (555) 123-4567',
                    'email': 'info@clinic.com',
                    'hours': {
                        'weekdays': 'Monday - Friday: 8:00 AM - 8:00 PM',
                        'saturday': 'Saturday: 9:00 AM - 5:00 PM',
                        'sunday': 'Sunday: Closed (Emergency services available)'
                    }
                }
            },
            {
                'page_name': 'contact',
                'section_type': 'Map',
                'template_choice': 'location_map',
                'order': 20,
                'is_active': True,
                'content': {
                    'title': 'Our Location',
                    'map_embed': 'https://www.google.com/maps/embed?pb=...',
                    'directions': 'Easy access from downtown via Highway 101'
                }
            }
        ]

        created_count = 0
        updated_count = 0
        
        for template_data in templates:
            section, created = PageSection.objects.update_or_create(
                page_name=template_data['page_name'],
                section_type=template_data['section_type'],
                template_choice=template_data['template_choice'],
                defaults={
                    'order': template_data['order'],
                    'is_active': template_data['is_active'],
                    'content': template_data['content']
                }
            )
            if created:
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(
                        f'✓ Created: {section.page_name} - {section.section_type}'
                    )
                )
            else:
                updated_count += 1
                self.stdout.write(
                    self.style.WARNING(
                        f'↻ Updated: {section.page_name} - {section.section_type}'
                    )
                )

        self.stdout.write(
            self.style.SUCCESS(
                f'\n✅ Process complete! Created {created_count} new sections, updated {updated_count} existing sections.'
            )
        )
        self.stdout.write(
            self.style.SUCCESS(
                f'\n📋 Available Templates:'
            )
        )
        self.stdout.write('   1. Hero Banner (homepage intro)')
        self.stdout.write('   2. Features Grid (why choose us)')
        self.stdout.write('   3. Services List (medical services)')
        self.stdout.write('   4. Testimonials Carousel (patient reviews)')
        self.stdout.write('   5. Statistics Counter (achievements)')
        self.stdout.write('   6. Call-to-Action (appointment booking)')
        self.stdout.write('   7. About Intro (company info)')
        self.stdout.write('   8. Mission/Vision (company values)')

