# Hospital Management System

A full-stack hospital management system built with Flask (Backend) and Vue.js (Frontend), featuring role-based dashboards for Admins, Doctors, and Patients.

## 🏗️ Technology Stack

**Backend:** Flask, SQLite, Redis, Celery, Flask-JWT-Extended  
**Frontend:** Vue.js 3, Vue Router, Vuex, Bootstrap 5, Axios

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- Node.js 18+
- Redis

### Setup (5 Terminals Required)

**Terminal 1: Backend Setup**
```bash
cd backend
python -m venv .venv
.venv\Scripts\activate  # Windows
pip install -r requirements.txt

# Set up environment variables (optional - see Configuration section)
# Create .env file if needed

# Initialize database
python database_setup.py
```

**Terminal 2: Redis**
```bash
# Option A: Using WSL (Recommended for Windows)
wsl
sudo apt update
sudo apt install redis-server 
redis-server

# Verify Redis is running:
redis-cli ping

```

**Terminal 3: Flask Backend**
```bash
cd backend
.venv\Scripts\activate
python run.py
```
Server runs on `http://localhost:5000`

**Terminal 4: Celery Worker**
```bash
cd backend
.venv\Scripts\activate
celery -A worker worker --loglevel=info
```


**Terminal 5: Celery Beat**
```bash
cd backend
.venv\Scripts\activate
celery -A worker beat --loglevel=info
```

**Terminal 6: Frontend**
```bash
cd frontend
npm install
npm run dev
```
Frontend runs on `http://localhost:3000`

## 👥 User Roles & Login

### Admin
- **Login:** admin@hospital.com / admin123
- Dashboard statistics, manage doctors/patients, view all appointments

### Doctor
- **Login:** dr.sharma@hospital.com / doctor123
- View appointments, manage patient queue, add diagnoses/prescriptions, set availability

### Patient
- **Login:** patient@example.com / patient123
- Book appointments, view history, export treatment records, manage profile

## 🔥 Key Features

### Authentication & Authorization
- JWT-based authentication
- Role-based access control (RBAC)
- Secure password hashing

### Appointment Management
- Prevent double bookings
- Real-time availability checking
- Status tracking (booked, completed, cancelled)

### Caching
- Redis caching for frequently accessed data
- 10-minute cache expiry
- Cache invalidation on updates

### Background Jobs
- **Daily Reminders:** Send appointment reminders every morning
- **Monthly Reports:** Generate and email doctor activity reports
- **CSV Export:** Async treatment history export

### Search & Filter
- Search doctors by name/specialization
- Search patients by name/contact
- Filter appointments by date/status

## 📧 Scheduled Email Recipients

The system sends automated emails to different user groups:

### 1. Daily Appointment Reminders (15:28 PM / 3:28 PM)
**Recipients:** Patients with appointments scheduled for today

- **Who receives:** All patients who have appointments scheduled for the current date
- **Appointment status:** Only appointments with status `'booked'` or `'scheduled'`
- **Email content:**
  - Patient's name
  - Doctor's name
  - Appointment date and time
  - Reminder message
- **Note:** If a patient has no appointments scheduled for today, they will not receive an email

### 2. Monthly Reports (15:29 PM / 3:29 PM)
**Recipients:** All active doctors in the system

- **Who receives:** All doctors with active user accounts (`is_active = True`)
- **When sent:** Runs daily, but only generates and sends reports on the 1st day of each month (for the previous month)
- **Email content:**
  - All appointments completed by that doctor in the previous month
  - Patient names and appointment details
  - Diagnosis provided
  - Treatments/prescriptions suggested
  - Treatment notes
  - Monthly appointment statistics
- **Note:** Each doctor receives their own personalized report with only their appointments

### 3. CSV Export Notifications (15:30 PM / 3:30 PM)
**Recipients:** All active patients in the system

- **Who receives:** All patients with active user accounts (`is_active = True`)
- **When sent:** Runs daily at the scheduled time
- **Email content:**
  - CSV file attachment containing their complete treatment history
  - File naming format: `{PatientName}_treatment_history_{timestamp}.csv`
  - Includes all completed appointments, diagnoses, treatments, and notes
- **Note:** 
  - Patients can also request CSV exports on-demand from their dashboard
  - Files are saved in the `backend/exports/` folder with the patient's name in the filename

## 📊 Database Schema

### Tables
- **users** - User authentication
- **doctors** - Doctor profiles
- **patients** - Patient information
- **departments** - Medical departments
- **doctor_availability** - Doctor schedules
- **appointments** - Appointment records
- **treatments** - Treatment history

## 🔌 API Endpoints

### Authentication
- `POST /api/auth/login` - User login
- `POST /api/auth/register` - User registration
- `GET /api/auth/me` - Get current user

### Admin
- `GET /api/admin/dashboard` - Dashboard stats
- `GET /api/admin/doctors` - List doctors
- `POST /api/admin/doctors` - Create doctor
- `PUT /api/admin/doctors/<id>` - Update doctor
- `DELETE /api/admin/doctors/<id>` - Delete doctor
- `GET /api/admin/patients` - List patients
- `GET /api/admin/appointments` - List appointments

### Doctor
- `GET /api/doctor/dashboard` - Dashboard data
- `GET /api/doctor/appointments` - Doctor's appointments
- `POST /api/doctor/appointments/<id>/complete` - Mark completed
- `POST /api/doctor/availability` - Set availability
- `GET /api/doctor/patients/<id>/history` - Patient history

### Patient
- `GET /api/patient/dashboard` - Dashboard data
- `GET /api/patient/appointments` - Patient's appointments
- `GET /api/patient/treatment-history` - Treatment history
- `GET /api/patient/profile` - Get profile
- `PUT /api/patient/profile` - Update profile
- `POST /api/patient/export-treatment-csv` - Export CSV

### Appointments
- `POST /api/appointments` - Book appointment
- `PUT /api/appointments/<id>/cancel` - Cancel appointment
- `PUT /api/appointments/<id>/reschedule` - Reschedule

### Search
- `GET /api/search/doctors` - Search doctors
- `GET /api/search/patients` - Search patients
- `GET /api/search/departments` - List departments
- `GET /api/search/doctor-availability` - Check availability

## ⚙️ Configuration

### Environment Variables (Optional)
Create a `.env` file in the `backend/` directory if you want to override defaults:

```env
# Example .env file
SECRET_KEY=your-secret-key
JWT_SECRET_KEY=your-jwt-secret-key
REDIS_URL=redis://localhost:6379/0
MAIL_USERNAME=your-email@gmail.com
MAIL_PASSWORD=your-app-password
MAIL_DEFAULT_SENDER=your-email@gmail.com
```

**Note:** The application will work with default values from `run.py` if no `.env` file is provided.


### Email Setup
Update email credentials in `backend/run.py` or `.env` file. For Gmail, use an App Password (not your regular password).

### Configuring Scheduled Task Times
The system has three scheduled email tasks that run automatically. To change their times, edit the `setup_periodic_tasks()` function in `backend/run.py`:

**Location:** `backend/run.py` (around lines 873-893)

**To change times, edit:**
- **Line 870:** `crontab(hour=15, minute=28)` for daily appointment reminders
- **Line 878:** `crontab(hour=15, minute=29)` for monthly reports  
- **Line 887:** `crontab(hour=15, minute=30)` for CSV exports

**Example:** To change reminders to 8:00 AM:
```python
crontab(hour=8, minute=0)
```

**Note:** After changing the times, restart Celery Beat for the changes to take effect.



## 🛠️ Troubleshooting

**Redis Connection Error:**
```bash
redis-server  # Start Redis manually
```


**Port Already in Use:**
- Change ports in `backend/run.py` (Flask) or `frontend/vite.config.js` (Vite)

## 📝 Notes

- Admin user is created automatically during database setup
- Default passwords are for development only
- Redis must be running for caching and Celery
- Both Celery Worker and Beat must run simultaneously
