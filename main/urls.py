from django.urls import path
from . import views

urlpatterns = [
    path('', views.landing_page, name='landing_page'),
    path('welcome/', views.welcome_page, name='welcome_page'),
    path('login/', views.login_page, name='login_page'),
]