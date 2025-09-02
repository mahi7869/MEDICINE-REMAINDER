"""Medtrack URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.urls import path,include
from MedtrackApp import views
from django.contrib.auth import views as auth_views

app_name = 'appointment'

urlpatterns = [
    path('appointment_list', views.appointment_list, name='appointment_list'),
    path('add_appointment/', views.add_appointment, name='add_appointment'),
    path('delete_appointment/<int:pk>/', views.delete_appointment, name='delete_appointment'),
    path('login/', include('django.contrib.auth.urls')),
    path('base/',views.base,name='base'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
    path('medicine_list/',views.medicine_list,name='medicine_list'),
    path('add_medicine/', views.add_medicine, name='add_medicine'),
    path('delete/<int:pk>/', views.delete_medicine, name='delete_medicine'),
   
]

