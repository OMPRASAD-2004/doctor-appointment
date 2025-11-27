# Dapp/forms.py
from django import forms
from django.contrib.auth.models import User
from .models import UserProfile

class RegisterForm(forms.Form):
    username = forms.CharField(max_length=100)
    password = forms.CharField(widget=forms.PasswordInput)
    confirm = forms.CharField(widget=forms.PasswordInput)
    USER_TYPE_CHOICES = (
        ('clinic', 'Clinic'),
        ('patient', 'Patient'),
    )
    user_type = forms.ChoiceField(choices=USER_TYPE_CHOICES)
from django import forms
from .models import Appointment

class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = '__all__'
