from django.http import HttpResponse
from django.shortcuts import render,redirect
from .models import biodata,bookData,EmployeeData,Student,bookData
from django.contrib.auth import authenticate, login,logout
from django.contrib import messages
from django.contrib.auth.models import User
# Create your views here.
def homepage(request):
    return render(request,"index.html")
def about(request):
    return render(request,"about.html")
def contact(request):
    return HttpResponse("my contact")
# def form(request):
#     return render(request,"form.html")
def userDetails(request):
    user_data= biodata.objects.all()
    # book_data= bookData.objects.all()
    Employee_data=EmployeeData.objects.all()
    print("\n user_data=",user_data)

    for i  in user_data:
        # print("/n name=",i.name)
        # print("/n age=",i.age)
        # print("/n gender=",i.gender)
        # print("/n email=",i.email)
        # print("/n phone number=",i.phone_number)
        # print("/n date of birth=",i.dob)
        context={
            "user_data":user_data,
            # "book_data":book_data,
            "Employee_Data":Employee_data,
            
        }

    return render(request,"userDetails.html",context)

def studentdetails(request):
    Student_data=Student.objects.all()
    student_filter=Student.objects.filter(is_active=True)
    student_age=Student.objects.filter(age=21)

    context2={
            "Student_data":Student_data,
            "student_filter":student_filter,
            "student_age":student_age,
     }
    return render(request,"studentdetais.html",context2)

def form(request):
    if request.method == "POST":
        name = request.POST.get('name')
        age = request.POST.get('age')
        email = request.POST.get('email')
        profile_pic = request.FILES.get('profile_pic')
        resume = request.FILES.get('resume')

        print("\nName:", name)
        print("Age:", age)
        print("Email:", email)
        print("Profile Picture:", profile_pic)
        print("Resume:", resume)

        Student.objects.create(
            name=name,
            age=age,
            email=email,
            profile_pic=profile_pic,
            resume=resume
        )
        return redirect("studentdetail")  # 

    return render(request, "form.html")


def update(request,id):
    Student_data=Student.objects.filter(id=id).first()
    print("\n student_data=",Student_data)
    if request.method=="POST":
        name=request.POST.get("name")
        age=request.POST.get("age")
        email=request.POST.get("email")
        Student_data.name=name
        Student_data.age=age
        Student_data.email=email
        Student_data.save()
        return redirect("studentdetail")
    print("get method called")
    context2={
            "Student_data":Student_data,
     }
    return render(request,"update.html",context2)

def studentform(request):
    stu_data = Student.objects.all()

    print("\n stu_data = ",stu_data)
    context = {
        "stu_data":stu_data
    }
    return render(request,"creat_student_table.html",context)
    

def deleteuser(request, id):
    student_data = Student.objects.filter(id=id).first()
    if student_data:
        student_data.delete()
    return redirect('studentform')

def activate_student(request, id):
    if request.method == 'POST':
        student = Student.objects.filter(id=id).first()
        student.is_active = True
        student.save()
    return redirect('studentform')
def deactivate_student(request, id):
    if request.method == 'POST':
        student = Student.objects.filter(id=id).first()
        student.is_active = False
        student.save()
    return redirect('studentform')


def book(request):
    book_data = bookData.objects.all()
    context = {
        "book_data":book_data
    }
    return render(request,"books.html",context)
def add_book(request):
    if request.method == "POST":
        titles = request.POST.get('titles')  # fixed name
        author = request.POST.get('author')
        price = request.POST.get('price')
        published_date = request.POST.get('published_date')

        print("\nTitle:", titles)
        print("Author:", author)
        print("Price:", price)
        print("Published Date:", published_date)

        bookData.objects.create(
            titles=titles,
            author=author,
            price=price,
            published_date=published_date
        )
        return redirect('book')  # make sure 'book' is a valid URL name
    return render(request, "addbooks.html")

def update_book(request,id):
    book_data = bookData.objects.filter(id=id).first()
    print("\n student = ",book_data)
    if request.method == "POST":
        titles = request.POST.get('titles')
        author = request.POST.get('author')
        price = request.POST.get('price')
        published_date = request.POST.get('published_date')
        print("\n t ",titles)
        print("\n a ",author)
        print("\n p ",price)
        book_data.titles = titles
        book_data.author = author
        book_data.price = price
        book_data.published_date = published_date
        book_data.save()
        print("Published Date:", book_data.published_date)
        return redirect("book")
    print("get method called")
    context ={
            "book_data":book_data,
    }
    return render(request,"bookedit.html",context)
def delete_book(request, id):
    if request.method == 'POST':
        book = bookData.objects.filter(id=id).first()
        book.delete()
    return redirect('book')

def loginpage(request):
 if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        print("username=",username)
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, "Login successful!")
            return redirect('home') 
        else:
            messages.error(request, "Invalid username or password")
        return render(request, 'login.html')
 return render(request, 'login.html')
def logoutpage(request):
    logout(request)
    return redirect('login')
def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        confirm = request.POST.get('confirm')

        if password != confirm:
            messages.error(request, "Passwords do not match.")
            return redirect('register')
        
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken.")
            return redirect('register')

        User.objects.create_user(username=username, password=password)
        
        messages.success(request, "Account created successfully. Please log in.")
        return redirect('login')

    return render(request, 'register.html')