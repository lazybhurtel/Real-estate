from django.db import models
from django.contrib.auth.models import User

class Client(models.Model):
    # This links each client to a specific user/agent
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    # Basic client info
    name = models.CharField(max_length=100)
    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True, null=True)

    # Real estate specific info
    budget = models.CharField(max_length=100, blank=True, null=True)
    preferences = models.TextField(blank=True, null=True) # e.g., "3BHK, Downtown"
    notes = models.TextField(blank=True, null=True)

    # Follow-up reminder field
    follow_up_date = models.DateTimeField(blank=True, null=True)

    # Automatically add the date when a client is created
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    
class Property(models.Model):
    # This links each property to a specific user/agent
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    # Basic property info
    title = models.CharField(max_length=200)
    address = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)

    # Choice field for status
    STATUS_CHOICES = [
        ('available', 'Available'),
        ('sold', 'Sold'),
        ('rented', 'Rented'),
    ]
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='available')

    description = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to='properties/', blank=True, null=True) # We'll handle images later

    # Automatically add the date when a property is created
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title