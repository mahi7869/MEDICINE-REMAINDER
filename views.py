from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Medicine,User
from django.contrib.auth import authenticate
from .forms import MedicineForm
from datetime import datetime, time
from django.utils.timezone import now
from .models import Appointment
from .forms import AppointmentForm
from datetime import date

def base(request):
    return render(request,'base.html',{})

def login(request):
    return render(request, 'login.html',{})

@login_required
def medicine_list(request):
    medicines = Medicine.objects.filter(user=request.user)
    return render(request, 'medicine_list.html', {
        'medicines': medicines
    })

@login_required
def add_medicine(request):
    form = MedicineForm(request.POST or None)
    if form.is_valid():
        medicine = form.save(commit=False)
        medicine.user = request.user
        medicine.save()
        return redirect('medicine_list')
    return render(request, 'add_medicine.html', {'form': form})

@login_required
def delete_medicine(request, pk):
    medicine = get_object_or_404(Medicine, pk=pk, user=request.user)
    medicine.delete()
    return redirect('medicine_list')


@login_required
def appointment_list(request):
    appts = Appointment.objects.filter(user=request.user, appointment_date__gte=date.today())
    return render(request, 'appointment_list.html', {'appointment': appts})

@login_required
def add_appointment(request):
    form = AppointmentForm(request.POST or None)
    if form.is_valid():
        app = form.save(commit=False)
        app.user = request.user
        app.save()
        return redirect('appointment_list')
    return render(request,'add_appointment.html',{'form': form})

@login_required
def delete_appointment(request, pk):
    appt = get_object_or_404(Appointment, pk=pk, user=request.user)
    appt.delete()
    return redirect('appointment_list')