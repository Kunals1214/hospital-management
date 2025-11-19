# Hospital/Clinic Management System

A comprehensive hospital management web application with a public-facing website and role-based management system.

## Technology Stack

### Backend
- Django 5.0
- Django REST Framework
- JWT Authentication
- PostgreSQL/SQLite
- Python 3.13

### Frontend
- Next.js 16 (App Router)
- React 18+
- TypeScript
- Tailwind CSS

---

## Project Structure

```
clinic/
├── backend/           # Django backend
│   ├── accounts/      # User authentication & roles
│   ├── appointments/  # Appointment management
│   ├── services/      # Medical services
│   ├── patients/      # Patient records
│   ├── billing/       # Invoice & payments
│   ├── content/       # CMS for website
│   └── hospital_backend/  # Django settings
│
└── frontend/          # Next.js frontend
    ├── app/           # App router pages
    ├── lib/           # Utilities & API client
    └── components/    # React components
```

---

## Quick Start

### Backend Setup

1. **Navigate to backend directory:**
```powershell
cd backend
```

2. **Install dependencies:**
```powershell
python -m pip install --user Django djangorestframework djangorestframework-simplejwt python-decouple django-cors-headers dj-database-url drf-yasg Pillow
```

3. **Run migrations:**
```powershell
python manage.py migrate
```

4. **Create superuser:**
```powershell
python manage.py createsuperuser
```

5. **Run development server:**
```powershell
python manage.py runserver
```

Backend will be available at: **http://localhost:8000**

- Admin Panel: http://localhost:8000/admin/
- API Documentation: http://localhost:8000/api/docs/
- API Endpoints: http://localhost:8000/api/

### Frontend Setup

1. **Navigate to frontend directory:**
```powershell
cd frontend
```

2. **Install dependencies:**
```powershell
npm install
```

3. **Run development server:**
```powershell
npm run dev
```

Frontend will be available at: **http://localhost:3000**

---

## Features Implemented

### Backend (Django)
- ✅ User model with role-based access (Admin, Doctor, Receptionist, Patient)
- ✅ JWT authentication endpoints
- ✅ Service management (CRUD)
- ✅ Appointment booking system
- ✅ Patient records
- ✅ Billing/Invoice models
- ✅ Content management (Gallery, Page Sections)
- ✅ API documentation (Swagger)
- ✅ CORS configuration for frontend

### Frontend (Next.js)
- ✅ Home page with hero section
- ✅ Services listing page
- ✅ Book appointment form
- ✅ Dashboard layout (Admin/Doctor/Receptionist)
- ✅ API client utilities
- ✅ Responsive design with Tailwind CSS

---

## API Endpoints

### Authentication
- `POST /api/auth/login/` - Login and get JWT tokens
- `POST /api/auth/refresh/` - Refresh access token

### Users
- `GET /api/users/` - List all users
- `GET /api/users/me/` - Get current user profile

### Services
- `GET /api/services/` - List active services (public)
- `GET /api/admin/services/` - Admin: Manage all services
- `POST /api/admin/services/` - Admin: Create service

### Appointments
- `GET /api/appointments/` - List appointments
- `POST /api/appointments/` - Create appointment

---

## User Roles

### Admin
- Full system access
- Manage users, services, content
- View analytics and reports

### Doctor
- View assigned appointments
- Access patient records
- Add consultation notes

### Receptionist
- Book appointments (online/phone/walk-in)
- Register patients
- Generate invoices

### Patient
- Book appointments online
- View appointment history

---

## Database Models

### Key Models:
- **User** - Extended Django user with roles
- **Service** - Medical services with pricing
- **Appointment** - Booking with status tracking
- **Patient** - Patient profiles and medical history
- **Invoice** - Billing and payment records
- **Gallery** - Image management for website
- **PageSection** - Dynamic content sections

---

## Environment Variables

### Backend (.env)
```env
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
DATABASE_URL=sqlite:///db.sqlite3
CORS_ALLOWED_ORIGINS=http://localhost:3000
JWT_ACCESS_TOKEN_LIFETIME=60
JWT_REFRESH_TOKEN_LIFETIME=10080
```

### Frontend (.env.local)
```env
NEXT_PUBLIC_API_URL=http://localhost:8000/api
NEXT_PUBLIC_SITE_NAME=Hospital Management System
NEXT_PUBLIC_SITE_URL=http://localhost:3000
```

---

## Next Steps

### Phase 1: Complete Backend APIs
- [ ] Add doctor profile endpoints
- [ ] Implement appointment availability checker
- [ ] Add patient registration API
- [ ] Create invoice generation endpoint

### Phase 2: Frontend Pages
- [ ] About page
- [ ] Doctors/Team page
- [ ] Gallery page
- [ ] Contact page with map

### Phase 3: Dashboard Features
- [ ] Admin dashboard with analytics
- [ ] Doctor appointments view
- [ ] Receptionist booking interface
- [ ] Patient management CRUD

### Phase 4: Advanced Features
- [ ] PDF invoice generation
- [ ] Email/SMS notifications
- [ ] Search and filtering
- [ ] Real-time availability calendar

### Phase 5: Production Readiness
- [ ] Set up PostgreSQL database
- [ ] Enable Redis caching
- [ ] Add rate limiting
- [ ] Security audit
- [ ] Performance optimization
- [ ] Deployment configuration

---

## Testing

### Backend Tests
```powershell
cd backend
python manage.py test
```

### Frontend Tests
```powershell
cd frontend
npm run test
```

---

## Deployment

### Backend (Django)
- Use Gunicorn as WSGI server
- Configure PostgreSQL database
- Set up static/media file storage
- Enable HTTPS and security headers

### Frontend (Next.js)
- Build for production: `npm run build`
- Deploy to Vercel or similar platform
- Configure environment variables

---

## Support

For issues or questions:
1. Check API documentation at `/api/docs/`
2. Review Django admin at `/admin/`
3. Check console logs for errors

---

## License

MIT License - feel free to use for your hospital/clinic management needs.
