

# Register your models here.
from django.contrib import admin
from .models import Citizen, Voter

admin.site.register(Citizen)
admin.site.register(Voter)