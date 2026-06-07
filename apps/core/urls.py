"""Core URLs: home, about, owner resources, tenant support, contact pages."""
from django.urls import path

from . import views

app_name = 'core'

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('about/', views.AboutView.as_view(), name='about'),
    path('owner-resources/', views.OwnerResourcesView.as_view(), name='owner_resources'),
    path('tenant-support/', views.TenantSupportView.as_view(), name='tenant_support'),
    path('request-service/', views.RequestServiceView.as_view(), name='request_service'),
    path('contact/', views.ContactView.as_view(), name='contact'),
    path('consultation/', views.ConsultationView.as_view(), name='consultation'),
    path('robots.txt', views.robots_txt, name='robots_txt'),
]
