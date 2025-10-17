from django import forms
from . models import User
from django.contrib.auth.forms import UserCreationForm




class RegisterForm(UserCreationForm):
    username = forms.CharField(max_length=20, label = 'Full-Name', widget=forms.TextInput(attrs={'class':'form-control'}))
    email = forms.EmailField(label = 'Email', widget=forms.EmailInput(attrs={'class':'form-control'}))
    password1 = forms.CharField(required=True, label = 'Password', widget=forms.PasswordInput(attrs={'class':'form-control'}))
    password2 = forms.CharField(required=True, label='Confirm-Password', widget=forms.PasswordInput(attrs={'class':'form-control'}))
    role = forms.ChoiceField(required=True,choices=User.Role_Choices,  widget=forms.Select(attrs={'class':'form-control'}))

    class Meta:
        model = User
        fields = ['username', 'email', 'role', 'password1', 'password2']



    



    



