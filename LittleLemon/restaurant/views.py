from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.shortcuts import render, redirect
from .models import MenuItem

def home(request):
    return render(request, "home.html")

def menu_page(request):
    return render(request, "menu.html", {"menu_items": MenuItem.objects.all()})

def booking_page(request):
    return render(request, "booking.html")

def register_page(request):
    form = UserCreationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, "Your account has been created.")
        return redirect("home")
    return render(request, "register.html", {"form": form})

def login_page(request):
    form = AuthenticationForm(request, data=request.POST or None)
    if request.method == "POST" and form.is_valid():
        login(request, form.get_user())
        return redirect("home")
    return render(request, "login.html", {"form": form})

def logout_page(request):
    if request.method == "POST":
        logout(request)
    return redirect("home")
