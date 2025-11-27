from django.http import HttpResponse
from django.shortcuts import render, redirect
from .models import ClinicDetails
from django.contrib.auth import authenticate, login,logout
from django.contrib import messages
from django.contrib.auth.models import User
from django.http import HttpResponse
from .models import Appointment

def form_view(request):
    return HttpResponse("This is the form view.")

# views.py
def homepage(request):
    # return redirect('Homepage')
    return render(request,"Homepage.html")
def clinic_list(request):
    clinics = ClinicDetails.objects.all()
    return render(request, 'Dapp/clinic_list.html', {'clinics': clinics})
# Create your views here.
# def registerpage(request): 
#      return HttpResponse(" Welcome to the Homepage!")
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .models import UserProfile

def loginpage(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        print("username=", username)

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, "Login successful!")

            try:
                profile = UserProfile.objects.get(user=user)
                if profile.user_type == 'clinic':
                    return redirect('clinicDetailsForm')  # Make sure this name exists in urls.py
                elif profile.user_type == 'patient':
                    return redirect('patientDetailsForm')  # Make sure this name exists in urls.py
                else:
                    return redirect('Homepage')  # Fallback
            except UserProfile.DoesNotExist:
                messages.error(request, "User profile not found.")
                return redirect('add_patient')
        else:
            messages.error(request, "Invalid username or password")

    return render(request, 'loginpage.html')

def logoutpage(request):
    logout(request)
    return redirect('loginpage')
from .models import UserProfile
from .forms import RegisterForm

def registerPage(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            confirm = form.cleaned_data['confirm']
            user_type = form.cleaned_data['user_type']

            if password != confirm:
                messages.error(request, "Passwords do not match.")
                return redirect('registerPage')

            if User.objects.filter(username=username).exists():
                messages.error(request, "Username already taken.")
                return redirect('registerPage')

            user = User.objects.create_user(username=username, password=password)
            UserProfile.objects.create(user=user, user_type=user_type)
            messages.success(request, "Account created successfully.")
            return redirect('loginpage')
    else:
        form = RegisterForm()

    return render(request, 'registerPage.html', {'form': form})



def departmentppage(request):
    return render(request,"department.html")

# views.py

def clinic_details_form(request):
    if request.method == 'POST':
        clinic_name = request.POST.get('clinic_name')
        contact = request.POST.get('clinic_contactno')
        email = request.POST.get('clinic_email')
        location = request.POST.get('clinic_location')
        description = request.POST.get('clinic_description')

        if clinic_name and email:
            ClinicDetails.objects.create(
                Clinic_name=clinic_name,
                Clinic_Contactno=contact,
                Clinic_email=email,
                Clinic_location=location,
                Clinic_description=description
            )
            messages.success(request, "Clinic details submitted successfully.")
            return redirect('Homepage')
        else:
            messages.error(request, "Please fill in all required fields.")
    return render(request, 'clinic_details_form.html')

# def patient_details_form(request):
#     if request.method == 'POST':
#         # Save patient details here
#         messages.success(request, "Patient details submitted successfully.")
#         return redirect('Homepage')
#     return render(request, 'patient_details_form.html')

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django import forms
from .models import Patient

# Define form inside views.py
class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = ['name', 'age', 'email', 'photo', 'report', 'is_admitted']

# View all patients
def patient_list(request):
    patients = Patient.objects.all()
    return render(request, 'clinic_details_form.html', {'patients': patients})

# Discharge patient
def discharge_patient(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    patient.is_admitted = False
    patient.save()
    messages.warning(request, 'Patient discharged.')
    return redirect('patient_list')

# Delete patient
def delete_patient(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    patient.delete()
    messages.error(request, 'Patient deleted.')
    return redirect('patient_list')

# Add New Patient
def add_patient(request):
    if request.method == 'POST':
        form = PatientForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Patient added successfully!')
            return redirect('patient_list')
    else:
        form = PatientForm()
    return render(request, 'add_patient.html', {'form': form})

# Edit Existing Patient
def edit_patient(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    if request.method == 'POST':
        form = PatientForm(request.POST, request.FILES, instance=patient)
        if form.is_valid():
            form.save()
            messages.success(request, 'Patient updated successfully!')
            return redirect('patient_list')
    else:
        form = PatientForm(instance=patient)
    return render(request, 'add_patient.html', {'form': form})

def facilities(request):
    return render(request, 'Facilities.html')

def docters(request):
    return render(request, 'doctors.html')

from django.shortcuts import render, redirect
from django.contrib import messages

def contacts_view(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        messages.success(request, "Your message has been sent successfully!")
        return redirect('contacts')  # Redirect to clear the form

    return render(request, 'contacts.html')
from .models import DepartmentDetails, DoctorDetails

def department_list(request):
    departments = DepartmentDetails.objects.all()
    return render(request, 'department.html', {'departments': departments})

def doctor_list(request):
    doctors = DoctorDetails.objects.select_related('department').all()
    return render(request, 'doctors.html', {'doctors': doctors})
def patient_list(request):
    patients = Patient.objects.all()
    return render(request, 'Homepage.html', {'patients': patients})

from .forms import AppointmentForm
def book_appointment(request):
    if request.method == 'POST':
        form = AppointmentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Appointment booked successfully!")
            return redirect('book_appointment')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = AppointmentForm()
    return render(request, 'appointment_form.html', {'form': form})


def appointment_list(request):
    appointments = Appointment.objects.order_by('-date')
    return render(request, 'appointment_list.html', {'appointments': appointments})
