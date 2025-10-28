from django.shortcuts import render

def landing_page(request):
    return render(request, "landing.html")

def welcome_page(request):
    return render(request, "welcome.html")

def login_page(request):
    return render(request, 'registration_login/login.html')