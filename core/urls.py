from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('add-client/', views.add_client, name='add_client'),
    path('add-property/', views.add_property, name='add_property'),
    path('register/', views.register, name='register'),  # ← ADD THIS LINE
]