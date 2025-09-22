from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('',views.index,name='index'),
    path('about/',views.about,name='about'),
    path('patient_register/',views.patient_register,name='patient_register'),
    path('doctors/',views.doctors,name='doctors'),
    path('bookappointment/<int:id>/',views.bookappointment,name='bookappointment'),
    path('myappointments/',views.myappointments,name='myappointments'),
    path('chat_view/<str:receiver_email>/',views.chat_view,name='chat_view'),

    
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)