from django.shortcuts import render


def home(request):
    return render(request, "recruitment/home.html")


def login_page(request):
    return render(request, "recruitment/login.html")


def dashboard(request):
    return render(request, "recruitment/dashboard.html")
