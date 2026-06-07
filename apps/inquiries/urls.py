"""POST endpoints for inbound forms. Pages themselves live in `core` views."""
from django.urls import path

from . import views

app_name = 'inquiries'

urlpatterns = [
    path('submit/contact/', views.submit_contact, name='submit_contact'),
    path('submit/consultation/', views.submit_consultation, name='submit_consultation'),
    path('submit/maintenance/', views.submit_maintenance, name='submit_maintenance'),
    path('thank-you/', views.thank_you, name='thank_you'),
]
