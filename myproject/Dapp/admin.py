from django.contrib import admin
from .models import ClinicDetails
from .models import *
# Register your models here.
@admin.register(ClinicDetails)
class ClinicDetailsAdmin(admin.ModelAdmin):
    list_display = ('Clinic_name', 'Clinic_Contactno', 'Clinic_email', 'Clinic_location', 'Clinic_description')
    search_fields = ('Clinic_name', 'Clinic_email')
    list_filter = ('Clinic_location',)

# admin.py
from django.contrib import admin
from .models import UserProfile

class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'user_type')

admin.site.register(UserProfile, UserProfileAdmin)

from django.contrib import admin
from .models import Patient

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('name', 'age', 'email', 'is_admitted')
    search_fields = ('name', 'email')
    list_filter = ('is_admitted',)
@admin.register(DepartmentDetails)
class DepartmentDetailsAdmin(admin.ModelAdmin):
    list_display = ('department_name', 'clinic')
    search_fields = ('department_name',)

@admin.register(DoctorDetails)
class DoctorDetailsAdmin(admin.ModelAdmin):
    list_display = ('doctor_name', 'doctor_specialization', 'clinic', 'department')
    search_fields = ('doctor_name', 'doctor_specialization')
    list_filter = ('department',)
