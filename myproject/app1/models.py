from django.db import models

# Create your models here.
class biodata(models.Model):
    name=models.CharField(max_length=100)
    age=models.IntegerField()
    gender=models.CharField(max_length=100)
    email=models.EmailField()
    dob=models.DateField()
    phone_number=models.IntegerField()
    address=models.TextField()
    adhar_number=models.IntegerField(default=0)


    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    def __str__(self):
        return self.name
    
class bookData(models.Model):
    title=models.CharField(max_length=100)
    author=models.CharField(max_length=100)
    publish_year=models.DateField()
    price=models.DecimalField(max_digits=5,decimal_places=2)
    contact=models.IntegerField()
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True) 
    
    def __str__(self):
        return self.title 
    
class EmployeeData(models.Model):
    E_name=models.CharField(max_length=100)
    E_department=models.CharField(max_length=50)
    E_joining_date=models.DateField()
    is_permanent=models.BooleanField()
    contact=models.IntegerField()
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True) 
    
    def __str__(self):
        return self.E_name 
    

class Student(models.Model):
    name=models.CharField(max_length=100)
    age=models.IntegerField()
    email=models.EmailField()
    profile_pic=models.ImageField(upload_to='profile_pics/', blank=True, null=True)
    resume=models.FileField(upload_to='resumes/', blank=True, null=True)
    is_active=models.BooleanField(default=True)
    def __str__(self):
        return self.name 
    
