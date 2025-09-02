from django import forms
from .models import Medicine
from .models import Appointment

class MedicineForm(forms.ModelForm):
    class Meta:
        model = Medicine
        fields = ['name', 'time']

class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['doctor_name', 'hospital', 'appointment_date', 'appointment_time']