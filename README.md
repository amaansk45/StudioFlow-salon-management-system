# StudioFlow — Salon & Studio Management System

A Django + Django REST Framework starter application with customer, staff and admin workflows.

## Features
- Custom user model with CUSTOMER / STAFF / ADMIN roles
- Registration, login and logout
- Public home, about, services, staff and contact pages
- Appointment requests and customer appointment history
- Staff dashboard for assigned appointments and status updates
- Staff profile working days and start/end time fields for schedule information
- Admin dashboard and CRUD through Django Admin
- REST API endpoints for services, staff and appointments
- SQLite database for development
- Responsive Bootstrap-based interface

## Setup (Windows PowerShell)
```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Open http://127.0.0.1:8000/

If PowerShell blocks activation, run:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

## URLs
- `/` public home
- `/about/`, `/services/`, `/staff/`, `/contact/`
- `/accounts/register/`, `/accounts/login/`, `/accounts/logout/`
- `/appointments/book/`, `/appointments/my/`
- `/dashboard/` role-based dashboard
- `/admin/` Django administration
- `/api/` REST API root
- `/api/services/`, `/api/staff/`, `/api/appointments/`

## Important notes
- Create the first admin using `python manage.py createsuperuser`.
- Staff accounts can be created in Django Admin by creating a user and setting role to `STAFF`, then creating a StaffProfile for that user.
- Assign staff and services to appointment records through admin, or extend the booking form to allow staff selection.
- This is a development starter. Before production, configure environment variables, secure SECRET_KEY, HTTPS, email delivery, backups, permissions, rate limiting and deployment settings.
