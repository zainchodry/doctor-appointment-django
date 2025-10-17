from django.urls import path
from . import views



urlpatterns = [
    path('book/<int:doctor_id>/', views.book_appointment, name='book_appointment'),
    path('my/', views.patient_appointments, name='patient_appointments'),
    path('doctor/', views.doctor_appointments, name='doctor_appointments'),
    path('cancel/<int:appointment_id>/', views.cancel_appointment, name='cancel_appointment'),
]
