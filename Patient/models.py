from django.db import models
import os
from Doctor.models import *

class Patient(models.Model):
    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]

   

    full_name = models.CharField(max_length=255)
    dob = models.DateField()
    password = models.CharField(max_length=100,default='123')

    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    phone = models.CharField(max_length=15)
    email = models.EmailField(unique=True)
    address = models.TextField()
    profile_image = models.ImageField(upload_to=os.path.join('static', 'PatientProfiles'))

    def __str__(self):
        return self.full_name
    
    class Meta:
        db_table = 'Patient'



class AppointmentsModel(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    appointment_date = models.DateTimeField(auto_now_add=True)
    description = models.TextField()
    status = models.CharField(max_length=10, default='Pending')

    def __str__(self):
        return self.patient.full_name
    
    class Meta:
        db_table = 'AppointmentsModel'


# models.py
from django.db import models

class ChatMessage(models.Model):
    sender_name = models.CharField(max_length=100)
    sender_email = models.EmailField()
    receiver_name = models.CharField(max_length=100)
    receiver_email = models.EmailField()
    message = models.TextField(blank=True, null=True)
    file = models.FileField(upload_to='chat_uploads/', blank=True, null=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['timestamp']
        db_table = 'ChatMessages'

    def __str__(self):
        return f"From {self.sender_name} to {self.receiver_name} at {self.timestamp}"



