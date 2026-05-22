from django.db import models
from django.utils import timezone

class Owner(models.Model):
    name = models.CharField(max_length=50)  
    number = models.CharField(max_length=50)
    address = models.TextField(blank=True)
    
    def __str__(self):
        return self.name  

class Veterinarian(models.Model):
    name = models.CharField(max_length=50)
    number = models.CharField(max_length=50)
    job_title = models.CharField(max_length=50)
    specification = models.CharField(max_length=120)
    
    def __str__(self):
        return self.name

class Pet(models.Model):
    owner = models.ForeignKey(Owner, on_delete=models.CASCADE, related_name='pets')
    color = models.CharField(max_length=50)
    breed = models.CharField(max_length=50)
    nickname = models.CharField(max_length=50)
    photo = models.ImageField(upload_to='pets/', blank=True, null=True)
    
    def __str__(self):
        return self.nickname

class Appointment(models.Model):
    veterinarian = models.ForeignKey(Veterinarian, on_delete=models.CASCADE, related_name='appointments')
    pet = models.ForeignKey(Pet, on_delete=models.CASCADE, related_name='appointments')
    number = models.CharField(max_length=50)
    date = models.DateField(default=timezone.now)
    description = models.TextField(blank=True)
    
    def __str__(self):
        return f"Прием {self.number} от {self.date}"

class MedicalCard(models.Model):
    pet = models.OneToOneField(Pet, on_delete=models.CASCADE, related_name='medical_card')
    number = models.CharField(max_length=50)
    code = models.CharField(max_length=50)
    opening_date = models.DateField(default=timezone.now)
    
    def __str__(self):
        return f"Карта {self.number}"

class Diagnosis(models.Model):
    appointment = models.ForeignKey(Appointment, on_delete=models.CASCADE, related_name='diagnoses')
    name = models.CharField(max_length=50)
    descriptions = models.CharField(max_length=100)
        
    def __str__(self):
        return self.name  

class Vaccination(models.Model):
    appointment = models.ForeignKey(Appointment, on_delete=models.CASCADE, related_name='vaccinations') 
    number = models.CharField(max_length=50)
    series = models.CharField(max_length=50)
        
    def __str__(self):
        return f"{self.number}"

class Examination(models.Model):
    appointment = models.ForeignKey(Appointment, on_delete=models.CASCADE, related_name='examinations')
    number = models.CharField(max_length=50)
    date = models.DateField(default=timezone.now)
    
    def __str__(self):
        return f"Осмотр {self.number}"

class Treatment(models.Model):
    appointment = models.ForeignKey(Appointment, on_delete=models.CASCADE, related_name='treatments')
    medication = models.CharField(max_length=100)   
    duration = models.CharField(max_length=50)
    dosage = models.CharField(max_length=50)
    
    def __str__(self):
        return self.medication