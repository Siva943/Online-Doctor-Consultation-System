
from django.shortcuts import render, redirect
from .models import *
from django.contrib import messages
from Patient.models import *
from django.core.paginator import Paginator


def doctorreg(request):
    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        specialization = request.POST.get('specialization')
        experience = request.POST.get('experience')
        address = request.POST.get('address')
        profile_image = request.FILES.get('profile_image')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password == confirm_password:

            doctor = Doctor(
                full_name=full_name,
                password = password,
                email=email,
                phone_number=phone,
                specialization=specialization,
                experience=experience,
                address=address,
                profile_image=profile_image
            )
            doctor.save()
            messages.success(request, 'Doctor Registration Successfull!')
            return redirect('login')
        else:
            messages.success(request, 'Password and Confirm Password not Matched!') 
            return redirect('doctorreg')


    return render(request, 'doctorregister.html')


def login(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        if Doctor.objects.filter(email=email, password=password).exists():
            doc = Doctor.objects.get(email=email)
            request.session['name']=doc.full_name
            request.session['email']=email
            request.session['login']='Doctor'
            return redirect('home')
        elif Patient.objects.filter(email=email, password=password).exists():
            pat = Patient.objects.get(email=email)
            request.session['name']=pat.full_name
            request.session['email']=email
            request.session['login']='Patient'
            return redirect('home')
        else:
            messages.success(request, 'Invalid Email or Password!')
            return redirect('login')

    return render(request, 'login.html')


def home(request):
    login = request.session['login']
    return render(request, 'home.html',{'login':login})

def logout(request):
    del request.session['login']
    del request.session['email']
    del request.session['name']
    return redirect('index')

def appointments(request):
    login = request.session['login']
    email = request.session['email']
    appointments = AppointmentsModel.objects.filter(doctor__email=email)
    paginator = Paginator(appointments, 4)  
    page_number = request.GET.get('page')  
    page_obj = paginator.get_page(page_number)  
    return render(request, 'appointments.html',{'data':page_obj,'login':login})


from django.core.mail import send_mail
from django.contrib import messages

def accept(request, id):
    appointment = AppointmentsModel.objects.get(id=id)
    appointment.status = 'Accepted'
    appointment.save()

    # Send email to patient
    patient_email = appointment.patient.email
    subject = "Appointment Accepted"
    message = (
        f"Dear {appointment.patient.full_name},\n\n"
        f"Your appointment with Dr. {appointment.doctor.full_name} has been accepted.\n"
        f"Please connect with the doctor through the online chat on our website.\n"
        f"Thank you for your trust in our service.\n"
        f"- Clinic Management"
    )
    send_mail(subject, message, 'your_email@example.com', [patient_email])

    messages.success(request, 'Accepted Successfully!')
    return redirect('appointments')
