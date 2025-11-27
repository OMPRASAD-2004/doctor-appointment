from django.db import models

# Create your models here.
class ClinicDetails(models.Model): 
    Clinic_name = models.CharField(max_length=100) 
    Clinic_Contactno = models.CharField(max_length=15)
    Clinic_email = models.EmailField(max_length=254)
    Clinic_location = models.CharField(max_length=255) 
    Clinic_description = models.TextField(blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    def __str__(self): 
     return self.Clinic_name
class DepartmentDetails(models.Model):
    department_name = models.CharField(max_length=100)
    department_description = models.TextField(blank=True)
    clinic = models.ForeignKey(ClinicDetails, on_delete=models.CASCADE, related_name='departments')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.department_name
class DoctorDetails(models.Model):
       doctor_name = models.CharField(max_length=100)
       doctor_specialization = models.CharField(max_length=100)
       doctor_contactno = models.CharField(max_length=15)
       doctor_email = models.EmailField(max_length=254)
       clinic = models.ForeignKey(ClinicDetails, on_delete=models.CASCADE, related_name='doctors')
       department = models.ForeignKey(DepartmentDetails, on_delete=models.CASCADE, related_name='doctors')
       created_at = models.DateTimeField(auto_now_add=True)
       updated_at = models.DateTimeField(auto_now=True)
       photo = models.ImageField(upload_to='doctor_photos/', blank=True, null=True)
       def __str__(self):
        return self.doctor_name   

from django.db import models
from django.contrib.auth.models import User

class UserProfile(models.Model):
    USER_TYPE_CHOICES = (
        ('clinic', 'Clinic'),
        ('patient', 'Patient'),
    )
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    user_type = models.CharField(max_length=10, choices=USER_TYPE_CHOICES)

    def __str__(self):
        return f"{self.user.username} - {self.user_type}"   
    
from django.db import models

class Patient(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField()
    photo = models.ImageField(upload_to='patient_photos/', blank=True, null=True)
    report = models.FileField(upload_to='medical_reports/', blank=True, null=True)
    is_admitted = models.BooleanField(default=True)

    def __str__(self):
        return self.name


from django.db import models

class Appointment(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    gender = models.CharField(max_length=10)
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    date = models.DateField()
    department = models.CharField(max_length=100)
    doctor = models.CharField(max_length=100)
    reason = models.TextField()
    report = models.FileField(upload_to='reports/', null=True, blank=True)

    def __str__(self):
        return f"{self.name} - {self.date}"
