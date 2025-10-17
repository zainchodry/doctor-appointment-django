from django.shortcuts import render, redirect
from django.contrib import messages
from . models import *
from . forms import *
from django.contrib.auth import authenticate, login as auth_login
from django.contrib.auth import logout as auth_logout



def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Account was created successfully!")
            return redirect('login')
    else:
        form = RegisterForm()

    context = {"form": form}
    return render(request, "register.html", context)




def login(request):
    if request.method == 'POST':
        email = request.POST['email']
        password = request.POST['password']
        user = authenticate(request, email = email, password = password)
        if user is not None:
            auth_login(request, user)
            messages.success(request, "you logged-in successfully")
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid Credentials")
    return render(request, "login.html")



def logout(request):
    auth_logout(request)
    messages.success(request, "You Logout Successfully")
    return redirect("login")




def dashboard(request):
    return render(request, "dashboard.html", {"user":request.user})



