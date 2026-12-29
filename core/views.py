from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.db.models import Count
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from .forms import RegisterForm, AppointmentForm
from .models import Service, StaffProfile, Appointment, User

def home(request):
    return render(request, "core/home.html", {"services": Service.objects.filter(is_active=True)[:3]})

def about(request):
    return render(request, "core/about.html")

def services(request):
    return render(request, "core/services.html", {"services": Service.objects.filter(is_active=True)})

def staff(request):
    return render(request, "core/staff.html", {"staff_members": StaffProfile.objects.filter(is_available=True).select_related("user")})

def contact(request):
    return render(request, "core/contact.html")

def register(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    form = RegisterForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, "Welcome to StudioFlow. Your account is ready.")
        return redirect("dashboard")
    return render(request, "registration/register.html", {"form": form})

@login_required
def dashboard(request):
    user = request.user
    if user.is_superuser or user.role == User.Roles.ADMIN:
        context = {
            "role": "Administrator",
            "total_appointments": Appointment.objects.count(),
            "pending": Appointment.objects.filter(status=Appointment.Status.REQUESTED).count(),
            "customers": User.objects.filter(role=User.Roles.CUSTOMER).count(),
            "services_count": Service.objects.count(),
            "appointments": Appointment.objects.select_related("customer", "service", "staff")[:8],
        }
    elif user.role == User.Roles.STAFF:
        profile = get_object_or_404(StaffProfile, user=user)
        context = {"role": "Staff", "appointments": Appointment.objects.filter(staff=profile).select_related("customer", "service")}
    else:
        context = {"role": "Customer", "appointments": Appointment.objects.filter(customer=user).select_related("service", "staff")[:8]}
    return render(request, "core/dashboard.html", context)
