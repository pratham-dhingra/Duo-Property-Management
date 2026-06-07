import os
import sys

sys.path.insert(0, os.path.abspath(os.path.dirname(os.path.dirname(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
os.environ['DJANGO_DEBUG'] = '1'

import django
django.setup()

from django.test import Client
from inquiries.models import MaintenanceRequest

c = Client()
before_count = MaintenanceRequest.objects.count()

# Full test submission with all required fields
data = {
    'full_name': 'Final Test User',
    'email': 'final.test@example.com',
    'phone': '+1 (972) 878-4926',
    'service_required': 'property_maintenance',
    'property_address': '999 Test Avenue, Test City, TX',
    'unit_number': '5C',
    'category': 'plumbing',
    'is_emergency': '',
    'description': 'Final test submission to verify form works correctly with all fields.',
    'preferred_access_time': 'Anytime this week',
}

resp = c.post('/submit/maintenance/', data, follow=True, HTTP_HOST='example.com')
after_count = MaintenanceRequest.objects.count()

print('=== Service Request Form Submission Test ===')
print(f'Status Code: {resp.status_code}')
print(f'Requests Before: {before_count}')
print(f'Requests After: {after_count}')
print(f'Request Created: {"✓ Yes" if after_count > before_count else "✗ No"}')

if after_count > before_count:
    new_req = MaintenanceRequest.objects.order_by('-submitted_at').first()
    print(f'\n=== Created Request Details ===')
    print(f'Full Name: {new_req.full_name}')
    print(f'Email: {new_req.email}')
    print(f'Service: {new_req.get_service_required_display()}')
    print(f'Category: {new_req.get_category_display()}')
    print(f'Property: {new_req.property_address}')
    print(f'Unit: {new_req.unit_number}')
    print(f'Status: {new_req.get_status_display()}')
    print(f'Priority: {new_req.get_priority_display()}')
    print(f'Emergency: {new_req.is_emergency}')
    print('\n✓ Form submission successful! Request is visible in admin.')
else:
    print('\n✗ Form submission failed. Checking for validation errors...')
    content = resp.content.decode('utf-8')
    if 'Please fix' in content:
        print('✗ Form has validation errors')
