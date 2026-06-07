#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from apps.inquiries.models import MaintenanceRequest

requests = MaintenanceRequest.objects.all().order_by('-created_at')
print(f'\n=== MAINTENANCE REQUESTS DATABASE CHECK ===\n')
print(f'Total records: {requests.count()}\n')

print('Last 5 requests:')
for i, req in enumerate(requests[:5], 1):
    print(f'\n{i}. {req.full_name}')
    print(f'   Email: {req.email}')
    print(f'   Service: {req.service_required}')
    print(f'   Status: {req.status}')

print('\n\n=== SERVICE CHOICES AVAILABLE ===\n')
for key, label in MaintenanceRequest.SERVICE_CHOICES:
    print(f'  {key:30} → {label}')
