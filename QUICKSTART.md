# Hospital Management System - Quick Start Guide

## ✅ Setup Complete!

Your Hospital/Clinic Management System is now running:

### 🔗 Access Points

- **Frontend (Next.js)**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **Django Admin**: http://localhost:8000/admin/
- **API Documentation**: http://localhost:8000/api/docs/

---

## 📁 Project Structure

```
clinic/
├── backend/              # Django REST API
│   ├── accounts/         # User authentication (Admin, Doctor, Receptionist, Patient)
│   ├── appointments/     # Appointment booking system
│   ├── services/         # Medical services CRUD
│   ├── patients/         # Patient records
│   ├── billing/          # Invoice & billing
│   ├── content/          # CMS (Gallery, Page Sections)
│   └── db.sqlite3        # SQLite database (created)
│
└── frontend/             # Next.js + TypeScript + Tailwind
    ├── app/              # Pages (Home, Services, Book, Dashboard)
    ├── lib/api.ts        # API client utilities
    └── .env.local        # Environment variables
```

---

## 🚀 Running the Servers

### Backend (Django)
```powershell
cd backend
python manage.py runserver
```

### Frontend (Next.js)
```powershell
cd frontend
npm run dev
```

---

## 👤 Create Admin User

To access the Django admin panel:

```powershell
cd backend
python manage.py createsuperuser
```

Follow prompts to create username/email/password.

---

## 🎯 What's Implemented

### ✅ Backend Features
- Custom User model with 4 roles (Admin, Doctor, Receptionist, Patient)
- JWT authentication endpoints (`/api/auth/login/`, `/api/auth/refresh/`)
- Services API (list, create, update, delete)
- Appointments API with booking functionality
- Patient records management
- Billing/Invoice system
- Content management (Gallery, Page Sections)
- API documentation (Swagger UI)
- CORS configured for frontend

### ✅ Frontend Features
- Home page with hero section and service preview
- Services listing page
- Book appointment form (multi-field)
- Dashboard layout with sidebar navigation
- API client utilities in `lib/api.ts`
- Responsive design with Tailwind CSS
- TypeScript for type safety

---

## 📡 API Endpoints

### Authentication
- `POST /api/auth/login/` - Get JWT tokens
- `POST /api/auth/refresh/` - Refresh access token

### Users
- `GET /api/users/` - List users
- `GET /api/users/me/` - Current user profile
- `POST /api/users/` - Create user

### Services
- `GET /api/services/` - Public services list
- `GET /api/admin/services/` - Admin view
- `POST /api/admin/services/` - Create service
- `PUT /api/admin/services/{id}/` - Update service
- `DELETE /api/admin/services/{id}/` - Delete service

### Appointments
- `GET /api/appointments/` - List appointments
- `POST /api/appointments/` - Book appointment
- `PUT /api/appointments/{id}/` - Update appointment

---

## 🗂️ Database Models

### User
- Roles: admin, doctor, receptionist, patient
- Fields: username, email, phone, role

### Service
- Fields: name, slug, description, category, price, duration, is_active, image

### Appointment
- Fields: appointment_number, patient, doctor, service, date, time_slot, status, booking_source
- Statuses: pending, confirmed, completed, cancelled
- Sources: online, phone, whatsapp, walk-in

### Patient
- Fields: patient_id, user, date_of_birth, gender, blood_group, address, medical_history

### Invoice
- Fields: invoice_number, appointment, patient, total_amount, payment_status

### Gallery & PageSection
- For CMS functionality

---

## 🔧 Next Development Steps

### Phase 1: Core Features
1. **Add Doctor Profiles**
   - Create DoctorProfile model with specialization, qualifications, bio
   - Add doctor listing and detail pages

2. **Appointment System Enhancement**
   - Add availability checker
   - Time slot management
   - Calendar view for doctors/receptionists

3. **Patient Dashboard**
   - View appointment history
   - Book appointments
   - View medical records

### Phase 2: Dashboard Implementations
1. **Admin Dashboard**
   - Analytics widgets (total appointments, patients, revenue)
   - User management interface
   - Service management CRUD UI

2. **Doctor Dashboard**
   - Today's appointments
   - Patient consultation interface
   - Add notes and prescriptions

3. **Receptionist Dashboard**
   - Quick appointment booking
   - Patient registration form
   - Invoice generation

### Phase 3: Public Website Pages
1. About Us page
2. Doctors/Team page with profiles
3. Gallery page
4. Contact page with Google Maps
5. Testimonials section

### Phase 4: Advanced Features
1. PDF invoice generation
2. Email notifications (appointment confirmations)
3. SMS reminders (optional)
4. Real-time appointment availability
5. Search and filtering

---

## 🛠️ Configuration

### Enable PostgreSQL (Production)
1. Install: `pip install psycopg2-binary`
2. Update `.env`:
```env
DATABASE_URL=postgresql://user:password@localhost:5432/hospital_db
```

### Enable Redis Caching
1. Install: `pip install django-redis redis`
2. Start Redis: `redis-server`
3. Uncomment Redis cache config in `settings.py`

### Enable Rate Limiting
1. Uncomment `django_ratelimit` in `INSTALLED_APPS`
2. Requires Redis cache backend

---

## 🧪 Testing

### Test Backend
```powershell
cd backend
python manage.py test
```

### Test Frontend
```powershell
cd frontend
npm run test
```

### Create Sample Data
```powershell
cd backend
python manage.py shell

from accounts.models import User
from services.models import Service

# Create sample service
Service.objects.create(
    name="Cardiology Consultation",
    slug="cardiology",
    description="Heart specialist consultation",
    price=150.00,
    duration=30
)
```

---

## 📦 Deployment Checklist

### Backend
- [ ] Set `DEBUG=False` in production
- [ ] Configure PostgreSQL database
- [ ] Set up static/media file storage (S3/Cloudinary)
- [ ] Configure email backend
- [ ] Enable HTTPS
- [ ] Set up Gunicorn/uWSGI
- [ ] Configure nginx reverse proxy

### Frontend
- [ ] Build: `npm run build`
- [ ] Set production API URL in `.env`
- [ ] Deploy to Vercel/Netlify
- [ ] Configure custom domain
- [ ] Enable analytics

---

## 🐛 Troubleshooting

### Backend won't start
- Check Python version: `python --version` (should be 3.8+)
- Verify migrations: `python manage.py showmigrations`
- Check for port conflicts on 8000

### Frontend won't start
- Delete `node_modules` and reinstall: `npm install`
- Clear Next.js cache: `rm -rf .next`
- Check for port conflicts on 3000

### CORS errors
- Verify `CORS_ALLOWED_ORIGINS` in `backend/hospital_backend/settings.py`
- Should include `http://localhost:3000`

---

## 📚 Additional Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [Next.js Documentation](https://nextjs.org/docs)
- [Tailwind CSS](https://tailwindcss.com/docs)

---

## 🎉 You're All Set!

The foundation is complete. Start building features, customize the design, and deploy your hospital management system!

**Happy Coding! 🏥💻**
