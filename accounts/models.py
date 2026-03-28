# accounts/models.py
from django.db import models

class Citizen(models.Model):
    citizen_id = models.CharField(max_length=50, unique=True)
    full_name = models.CharField(max_length=200)
    date_of_birth = models.DateField(null=True, blank=True)
    address = models.TextField(blank=True)
    phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    is_eligible = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.full_name

class Voter(models.Model):
    citizen = models.OneToOneField(Citizen, on_delete=models.CASCADE)
    voter_registration_number = models.CharField(max_length=50, unique=True)
    registration_date = models.DateField(auto_now_add=True)
    has_voted = models.BooleanField(default=False)
    voted_at = models.DateTimeField(null=True, blank=True)
    ward_number = models.IntegerField(null=True, blank=True)
    polling_station = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"{self.citizen.full_name} - {self.voter_registration_number}"