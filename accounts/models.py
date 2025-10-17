from django.db import models
from django.contrib.auth.models import AbstractUser



class User(AbstractUser):
    Role_Choices = [
        ('admin', 'Admin'),
        ('doctor', 'Doctor'),
        ('patient', 'Patient')
    ]


    email = models.EmailField(unique=True)
    role = models.CharField(max_length=20, choices=Role_Choices)


    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']



    def __str__(self):
        return f"{self.username}"
    
    