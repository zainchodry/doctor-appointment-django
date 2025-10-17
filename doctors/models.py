from django.db import models
from django.conf import settings
from django.contrib.auth import get_user_model

User = get_user_model()

class Specialization(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class DoctorProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    specialization = models.ForeignKey(Specialization, on_delete=models.SET_NULL, null=True, blank=True)
    experience = models.PositiveIntegerField(null=True, blank=True, help_text="Experience in years")
    fee = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True)
    available_days = models.CharField(max_length=100, blank=True, null=True, help_text="e.g. Mon, Wed, Fri")
    start_time = models.TimeField(blank=True, null=True)
    end_time = models.TimeField(blank=True, null=True)
    bio = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to='doctor_images/', blank=True, null=True)


    def __str__(self):
        return f"Dr. {self.user.username} ({self.specialization})"
    

    
