from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import ClientForm, PropertyForm  # Import both forms!
from .models import Client, Property
from django.contrib.auth import login
from .forms import ClientForm, PropertyForm, CustomUserCreationForm  # Add CustomUserCreationForm

def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            print(f"DEBUG: User created - {user.username}")  # ← ADD THIS
            login(request, user)
            print(f"DEBUG: User logged in - {request.user}")  # ← ADD THIS
            return redirect('dashboard')
        else:
            print(f"DEBUG: Form errors - {form.errors}")  # ← ADD THIS
    else:
        form = CustomUserCreationForm()
    return render(request, 'core/register.html', {'form': form})

@login_required
def dashboard(request):
    # Get the current logged-in user
    user = request.user
    # Get only the clients and properties belonging to this user
    my_clients = Client.objects.filter(user=user)
    my_properties = Property.objects.filter(user=user)
    
    context = {
        'clients': my_clients,
        'properties': my_properties
    }
    return render(request, 'core/dashboard.html', context)

def add_client(request):
    if request.method == 'POST':
        form = ClientForm(request.POST)
        if form.is_valid():
            client = form.save(commit=False)
            client.user = request.user  # Set the logged-in user
            client.save()
            return redirect('dashboard')  # Go back to dashboard after saving
    else:
        form = ClientForm()
    
    return render(request, 'core/clients.html', {'form': form})

def add_property(request):
    if request.method == 'POST':
        form = PropertyForm(request.POST, request.FILES)  # Note: request.FILES for images
        if form.is_valid():
            property = form.save(commit=False)
            property.user = request.user  # Set the logged-in user
            property.save()
            return redirect('dashboard')  # Go back to dashboard after saving
    else:
        form = PropertyForm()
    
    return render(request, 'core/add_property.html', {'form': form})