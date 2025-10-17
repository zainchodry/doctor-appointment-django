from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Appointment
from .forms import AppointmentForm
from doctors.models import DoctorProfile

@login_required
def book_appointment(request, doctor_id):
    if request.user.role != 'patient':
        messages.error(request, "Only patients can book appointments.")
        return redirect('dashboard')

    doctor = get_object_or_404(DoctorProfile, id=doctor_id)

    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.patient = request.user
            appointment.doctor = doctor
            try:
                appointment.save()
                messages.success(request, "Appointment booked successfully!")
                return redirect('patient_appointments')
            except:
                messages.error(request, "This time slot is already booked.")
    else:
        form = AppointmentForm(initial={'doctor': doctor})

    return render(request, 'book_appointment.html', {'form': form, 'doctor': doctor})


@login_required
def patient_appointments(request):
    if request.user.role == 'admin':
        appointments = Appointment.objects.filter(patient__role='patient').select_related('doctor', 'patient')

    elif request.user.role == 'patient':
        appointments = Appointment.objects.filter(patient=request.user).select_related('doctor')

    else:
        return redirect('dashboard')

    return render(request, 'patient_appointments.html', {'appointments': appointments})


@login_required
def doctor_appointments(request):
    # Admin can see all doctor appointments
    if request.user.role == 'admin':
        appointments = Appointment.objects.filter(doctor__user__role='doctor').select_related('doctor', 'patient')

    # Doctor can see only their own appointments
    elif request.user.role == 'doctor':
        appointments = Appointment.objects.filter(doctor__user=request.user).select_related('patient', 'doctor')

    # Other roles redirected
    else:
        return redirect('dashboard')

    return render(request, 'doctor_appointments.html', {'appointments': appointments})



@login_required
def cancel_appointment(request, appointment_id):
    appointment = get_object_or_404(Appointment, id=appointment_id, patient=request.user)
    appointment.status = 'cancelled'
    appointment.save()
    messages.info(request, "Appointment cancelled successfully.")
    return redirect('patient_appointments')
