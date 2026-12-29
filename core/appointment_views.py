from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.core.exceptions import PermissionDenied
from .forms import AppointmentForm
from .models import Appointment, User, StaffProfile

@login_required
def book_appointment(request):
    form = AppointmentForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        appointment = form.save(commit=False)
        appointment.customer = request.user
        appointment.save()
        messages.success(request, "Your appointment request has been submitted.")
        return redirect("my_appointments")
    return render(request, "core/appointment_form.html", {"form": form})

@login_required
def my_appointments(request):
    qs = Appointment.objects.select_related("customer", "service", "staff__user")
    if request.user.role == User.Roles.STAFF:
        profile = get_object_or_404(StaffProfile, user=request.user)
        qs = qs.filter(staff=profile)
    elif not (request.user.is_superuser or request.user.role == User.Roles.ADMIN):
        qs = qs.filter(customer=request.user)
    return render(request, "core/appointments.html", {"appointments": qs})

@login_required
def update_appointment_status(request, pk):
    if request.method != "POST":
        raise PermissionDenied
    appointment = get_object_or_404(Appointment, pk=pk)
    is_admin = request.user.is_superuser or request.user.role == User.Roles.ADMIN
    is_assigned_staff = request.user.role == User.Roles.STAFF and hasattr(request.user, "staff_profile") and appointment.staff_id == request.user.staff_profile.id
    if not (is_admin or is_assigned_staff):
        raise PermissionDenied
    new_status = request.POST.get("status")
    allowed = {choice for choice, _ in Appointment.Status.choices}
    if new_status in allowed:
        appointment.status = new_status
        appointment.save(update_fields=["status"])
        messages.success(request, "Appointment status updated.")
    return redirect("my_appointments")
