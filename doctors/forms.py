from django import forms
from .models import DoctorProfile

class DoctorProfileForm(forms.ModelForm):
    class Meta:
        model = DoctorProfile
        fields = [
            'specialization',
            'experience',
            'fee',
            'available_days',
            'start_time',
            'end_time',
            'bio',
            'image'
        ]
        widgets = {
            'specialization': forms.Select(attrs={
                'class': 'form-control',
                'placeholder': 'Select specialization'
            }),
            'experience': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter experience in years',
                'min': '0'
            }),
            'fee': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Consultation fee',
                'step': '0.01',
                'min': '0'
            }),
            'available_days': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. Mon, Wed, Fri'
            }),
            'start_time': forms.TimeInput(attrs={
                'class': 'form-control',
                'type': 'time'
            }),
            'end_time': forms.TimeInput(attrs={
                'class': 'form-control',
                'type': 'time'
            }),
            'bio': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Write something about yourself',
                'rows': 4
            }),
            'image': forms.ClearableFileInput(attrs={
                'class': 'form-control'
            }),
        }
