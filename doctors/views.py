from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import DoctorProfile
from .forms import DoctorProfileForm
from accounts.models import User


from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import DoctorProfile
from .forms import DoctorProfileForm

@login_required
def doctor_dashboard(request):
    if request.user.role != 'doctor':
        return redirect('dashboard')

    profile, created = DoctorProfile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        form = DoctorProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile saved successfully!")
            return redirect('doctor_dashboard')
    else:
        form = DoctorProfileForm(instance=profile)

    profile_complete = (
        profile.specialization and
        profile.experience and
        profile.fee and
        profile.available_days and
        profile.start_time and
        profile.end_time
    )

    context = {
        'form': form,
        'profile': profile,
        'profile_complete': profile_complete,
    }

    return render(request, 'doctor_dashboard.html', context)



def doctor_list(request):
    doctors = DoctorProfile.objects.select_related('user', 'specialization').all()
    return render(request, 'doctor_list.html', {'doctors': doctors})


def doctor_detail(request, pk):
    doctor = get_object_or_404(DoctorProfile, pk=pk)
    return render(request, 'doctor_detail.html', {'doctor': doctor})
