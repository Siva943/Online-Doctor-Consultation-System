from django.shortcuts import render, redirect, get_object_or_404
from .models import *
from django.contrib import messages
from django.core.paginator import Paginator
from django.core.mail import send_mail
from  Doctor.models import *

# Create your views here.
def index(request):
    return render(request, 'index.html')


def about(request):
    return render(request, 'about.html')


from django.shortcuts import render, redirect
from .models import Patient
from django.contrib import messages

def patient_register(request):
    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        dob = request.POST.get('dob')
        gender = request.POST.get('gender')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        address = request.POST.get('address')
        profile_image = request.FILES.get('profile_image')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password == confirm_password:
        # Create and save patient record
            patient = Patient(
                full_name=full_name,
                password = password,
                dob=dob,
                gender=gender,
                phone=phone,
                email=email,
                address=address,
                profile_image=profile_image
            )
            patient.save()

            messages.success(request, "Patient Registered Successfully!")
            return redirect('login')
        else:
            messages.success(request, 'Password and Confirm Password not Matched!') 
            return redirect('patient_register')  

    return render(request, 'patientregister.html')


def doctors(request):
    login = request.session['login']
    doctors = Doctor.objects.all()
    return render(request, 'doctors.html',{'doctors':doctors, 'login':login})

from django.core.mail import send_mail
from django.contrib import messages

def bookappointment(request, id):
    login = request.session['login']
    email = request.session['email']
    patient = Patient.objects.filter(email=email)

    if request.method == 'POST':
        description = request.POST['description']
        patient = Patient.objects.get(email=email)
        doctor = Doctor.objects.get(id=id)

        appointment = AppointmentsModel.objects.create(
            patient=patient,
            doctor=doctor,
            description=description
        )
        appointment.save()

        # Send email to patient
        subject = "Appointment Confirmation"
        message = (
            f"Dear {patient.full_name},\n\n"
            f"Your appointment with Dr. {doctor.full_name} has been successfully booked.\n"
            f"Description: {description}\n\n"
            f"Thank you for choosing our healthcare services.\n"
            f"- Clinic Management"
        )
        send_mail(subject, message, 'your_email@example.com', [email])

        messages.success(request, "Appointment Booked Successfully!")
        return redirect('bookappointment', id)

    return render(request, 'bookappointment.html', {'id': id, 'patient': patient, 'login': login})


def myappointments(request):
    login = request.session['login']
    email = request.session['email']
    appointments = AppointmentsModel.objects.filter(patient__email=email)
    paginator = Paginator(appointments, 4)  
    page_number = request.GET.get('page')  
    page_obj = paginator.get_page(page_number)  
    return render(request, 'myappointments.html',{'data':page_obj,'login':login})



# views.py
from django.shortcuts import render, redirect
from .models import ChatMessage
from django.utils import timezone

def chat_view(request, receiver_email):
    login = request.session['login']
    if not request.session.get('email'):
        return redirect('login')  # adjust based on your login logic

    sender_email = request.session['email']
    sender_name = request.session.get('name', 'Anonymous')  # or adjust as needed
    
    # Assuming receiver info is fetched from a user model or session
    if receiver_email == sender_email:
        return render(request, 'chat.html', {'error': "Cannot message yourself."})
    if Patient.objects.filter(email=receiver_email).exists():
            receiver = Patient.objects.get(email=receiver_email)
            receiver_name = receiver.full_name
    else:
        receiver = Doctor.objects.get(email=receiver_email)
        receiver_name = receiver.full_name
        print(receiver_name)
    if request.method == 'POST':
        msg = request.POST.get('message')
        file = request.FILES.get('file')
        

        ChatMessage.objects.create(
            sender_name=sender_name,
            sender_email=sender_email,
            receiver_name=receiver_name,
            receiver_email=receiver_email,
            message=msg,
            file=file,
            timestamp=timezone.now()
        )
        return redirect('chat_view', receiver_email=receiver_email)

    messages = ChatMessage.objects.filter(
        sender_email__in=[sender_email, receiver_email],
        receiver_email__in=[sender_email, receiver_email]
    )

    return render(request, 'chat.html', {
        'messages': messages,
        'receiver_email': receiver_email,
        'sender_email': sender_email,
        'receiver_name':receiver_name,
        'login':login
    })