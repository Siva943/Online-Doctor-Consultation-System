from django.db import models
import os

class Doctor(models.Model):
    full_name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=100,default='123')

    phone_number = models.IntegerField()
    address = models.TextField()
    specialization = models.CharField(max_length=100)
    experience = models.IntegerField()
    profile_image = models.ImageField(upload_to=os.path.join('static', 'DoctorProfiles'))
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.full_name
    
    class Meta:
        db_table = 'Doctor'
