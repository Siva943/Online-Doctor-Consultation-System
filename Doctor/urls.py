from django.urls import path
from . import views

urlpatterns = [
    path('doctorreg/',views.doctorreg, name="doctorreg"),
    path('login/',views.login, name="login"),
    path('home/',views.home,name='home'),
    path('logout/',views.logout,name='logout'),
    path('appointments/',views.appointments,name='appointments'),
    path('accept/<int:id>/',views.accept,name='accept'),


    
]