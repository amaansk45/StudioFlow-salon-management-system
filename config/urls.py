from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from core import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("services/", views.services, name="services"),
    path("staff/", views.staff, name="staff"),
    path("contact/", views.contact, name="contact"),
    path("accounts/", include("django.contrib.auth.urls")),
    path("accounts/register/", views.register, name="register"),
    path("appointments/", include("core.appointment_urls")),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("api/", include("core.api_urls")),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
