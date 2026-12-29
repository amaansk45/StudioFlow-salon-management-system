from django.urls import path
from . import appointment_views
urlpatterns = [
    path("book/", appointment_views.book_appointment, name="book_appointment"),
    path("my/", appointment_views.my_appointments, name="my_appointments"),
    path("<int:pk>/status/", appointment_views.update_appointment_status, name="update_appointment_status"),
]
