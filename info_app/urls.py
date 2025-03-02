# info_app/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('contact/', views.send_email_api, name='send_email_api'),
]
