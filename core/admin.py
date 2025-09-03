from django.contrib import admin
from .models import Client, Property  # Import our models

# Register your models here so they appear in the admin panel
admin.site.register(Client)
admin.site.register(Property)