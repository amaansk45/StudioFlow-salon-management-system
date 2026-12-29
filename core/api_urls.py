from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .api_views import ServiceViewSet, StaffViewSet, AppointmentViewSet
router = DefaultRouter()
router.register("services", ServiceViewSet, basename="api-service")
router.register("staff", StaffViewSet, basename="api-staff")
router.register("appointments", AppointmentViewSet, basename="api-appointment")
urlpatterns = [path("", include(router.urls))]
