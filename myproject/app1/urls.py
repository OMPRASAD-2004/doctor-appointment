from django.urls import path
from .views import *
urlpatterns=[
    path('home/',homepage,name='home'),
    path('about/',about,name='about'),
    path('contact/',contact,name='contact'),
    path('userDetails/',userDetails,name='userDetails'),
    path('studentdetails/',studentdetails,name='studentdetail'),
    path('form/',form,name='form'),
    path("update/<int:id>/",update,name="update"),
    path("delete/<int:id>/",deleteuser,name="delete"),
    path('studentform/', studentform, name='studentform'),
    path('activate_student/<int:id>/', activate_student, name='activate_student'),
    path('deactivate_student/<int:id>/', deactivate_student, name='deactivate_student'),
    path('books/',book,name='book'),
    path("addbook/",add_book,name="addbook"),
    path('deletebook/<int:id>/',delete_book, name='deletebook'),
    path("edit/<int:id>/",update_book,name="edit_book"),
    path("login/",loginpage,name="login"),
    path("logoutpage/",logoutpage,name="logoutpage"),
    path("register/",register_view,name="register"),
]
