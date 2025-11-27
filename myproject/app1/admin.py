from django.contrib import admin

# Register your models here.
from .models import biodata
from .models import *

# admin.site.register(biodata)
@admin.register(biodata)
class biodataAdmin(admin.ModelAdmin):
    list_display=('name','age','gender','email','phone_number','dob','created_at','updated_at')
    search_fields=('name','email')
    list_filter=('gender','dob')

@admin.register(bookData)
class bookDataAdmin(admin.ModelAdmin):
    list_display=('title','author','publish_year','price','contact','created_at','updated_at')
    search_fields=('title','author')
    list_filter=('price',)

@admin.register(EmployeeData)
class EmployeeDataAdmin(admin.ModelAdmin):
    list_display=('E_name','E_department','E_joining_date','is_permanent','contact','created_at','updated_at')
    search_fields=('E_name','E_department')
    list_filter=('is_permanent',)

@admin.register(Student)
class Student(admin.ModelAdmin):
    list_display=('id','name','age','email','is_active')
    search_fields=('name','email')
    list_filter=('age',)