from django.urls import path 
from . import views 
 
urlpatterns = [ 
            path('appointment/', views.book_appointment, name='book_appointment'),
            path('Homepage/', views.homepage, name='Homepage'),
            path('registerPage/', views.registerPage, name='registerPage'),
            path('clinic-details/', views.clinic_details_form, name='clinicDetailsForm'),
            path('patient-details/', views.add_patient, name='patientDetailsForm'),
            path('loginpage/', views.loginpage, name='loginpage'),
            path('logoutpage/', views.logoutpage, name='logoutpage'),
            path('clinic_list/', views.clinic_list, name='clinic_list'),
            path('departmentppage/', views.department_list, name='department'),
            path('docter/', views.doctor_list, name='docter'),
            path('patient/', views.patient_list, name='patient_list'),
            path('add/', views.add_patient, name='add_patient'),
            path('edit/<int:pk>/', views.edit_patient, name='edit_patient'),
            path('discharge/<int:pk>/', views.discharge_patient, name='discharge_patient'),
            path('delete/<int:pk>/', views.delete_patient, name='delete_patient'),
            path('facilities/', views.facilities, name='facilities'),
            path('contacts/', views.contacts_view, name='contacts'),
            path('form/', views.form_view, name='form_view'),
            
            path('appointments/', views.appointment_list, name='appointment_list'),

] 