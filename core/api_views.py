from rest_framework import permissions, serializers, viewsets
from .models import Appointment, Service, StaffProfile, User


class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = "__all__"
        read_only_fields = ("id", "created_at")


class StaffSerializer(serializers.ModelSerializer):
    name = serializers.CharField(source="user.get_full_name", read_only=True)

    class Meta:
        model = StaffProfile
        fields = ("id", "name", "designation", "bio", "experience_years", "specialties", "photo", "is_available")


class AppointmentSerializer(serializers.ModelSerializer):
    customer_name = serializers.CharField(source="customer.get_full_name", read_only=True)
    service_name = serializers.CharField(source="service.name", read_only=True)

    class Meta:
        model = Appointment
        fields = ("id", "customer", "customer_name", "service", "service_name", "staff", "appointment_date", "appointment_time", "notes", "status", "created_at")
        read_only_fields = ("customer", "status", "created_at")


class IsAdminOrReadOnly(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user.is_authenticated and (request.user.is_superuser or request.user.role == User.Roles.ADMIN)


class ServiceViewSet(viewsets.ModelViewSet):
    queryset = Service.objects.filter(is_active=True)
    serializer_class = ServiceSerializer
    permission_classes = [IsAdminOrReadOnly]


class StaffViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = StaffProfile.objects.filter(is_available=True).select_related("user")
    serializer_class = StaffSerializer


class AppointmentViewSet(viewsets.ModelViewSet):
    serializer_class = AppointmentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        qs = Appointment.objects.select_related("customer", "service", "staff")
        if user.is_superuser or user.role == User.Roles.ADMIN:
            return qs
        if user.role == User.Roles.STAFF and hasattr(user, "staff_profile"):
            return qs.filter(staff=user.staff_profile)
        return qs.filter(customer=user)

    def perform_create(self, serializer):
        serializer.save(customer=self.request.user)
