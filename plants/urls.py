from django.urls import path

from . import views

app_name = 'plants'

urlpatterns = [
    path('ping/', views.ping, name='ping'),
]
