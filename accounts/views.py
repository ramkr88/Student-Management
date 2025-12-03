from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.shortcuts import redirect, render

from .forms import StudentLoginForm, StudentRegistrationForm
from .models import StudentProfile


def register(request):
    if request.method == "POST":
        form = StudentRegistrationForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data["name"]
            email = form.cleaned_data["email"]
            phone = form.cleaned_data["phone"]
            password = form.cleaned_data["password"]

            first_name = name
            username = email

            user = User.objects.create_user(
                username=username,
                email=email,
                first_name=first_name,
                password=password,
            )
            StudentProfile.objects.create(user=user, phone=phone)

            messages.success(request, "Registration successful. You can now log in.")
            return redirect("login")
    else:
        form = StudentRegistrationForm()

    return render(request, "accounts/register.html", {"form": form})


def login_view(request):
    if request.method == "POST":
        form = StudentLoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data["email"]
            password = form.cleaned_data["password"]

            try:
                user_obj = User.objects.get(email=email)
                user = authenticate(
                    request, username=user_obj.username, password=password
                )
            except User.DoesNotExist:
                user = None

            if user is not None:
                login(request, user)
                return redirect("home")
            messages.error(request, "Invalid email or password.")
    else:
        form = StudentLoginForm()

    return render(request, "accounts/login.html", {"form": form})


def logout_view(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect("login")


@login_required
def home(request):
    return render(request, "accounts/home.html")
