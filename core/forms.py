from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Appointment, Service, User


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=150, required=True)

    class Meta:
        model = User
        fields = ("username", "first_name", "last_name", "email", "password1", "password2")


class AppointmentForm(forms.ModelForm):
    service = forms.ModelChoiceField(queryset=Service.objects.filter(is_active=True))

    class Meta:
        model = Appointment
        fields = ("service", "appointment_date", "appointment_time", "notes")
        widgets = {
            "appointment_date": forms.DateInput(attrs={"type": "date"}),
            "appointment_time": forms.TimeInput(attrs={"type": "time"}),
            "notes": forms.Textarea(attrs={"rows": 3, "placeholder": "Any preferences or notes?"}),
        }
