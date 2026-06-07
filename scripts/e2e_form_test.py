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

# Step 1: Simulate user visiting the /request-service/ page with a service parameter
print('=== Step 1: GET /request-service/?service=Property%20Maintenance ===')
resp = c.get('/request-service/?service=Property%20Maintenance', HTTP_HOST='example.com')
print(f'Status: {resp.status_code}')
content_get = resp.content.decode('utf-8')
print(f'Form rendered: {"<form" in content_get}')
print(f'service_required field present: {"name=\"service_required\"" in content_get}')

# Get CSRF token from the response
import re
csrf_match = re.search(r'<input[^>]*name="csrfmiddlewaretoken"[^>]*value="([^"]+)"', content_get)
csrf_token = csrf_match.group(1) if csrf_match else None
print(f'CSRF token found: {csrf_token is not None}')

# Step 2: Simulate user filling out the form and submitting
print('\n=== Step 2: POST /submit/maintenance/ ===')
before_count = MaintenanceRequest.objects.count()

data = {
    'full_name': 'Sangeeta Sharma',  # User's name from screenshot
    'email': 'animalrescuebrigade1@gmail.com',
    'phone': '7289061107',
    'service_required': 'Property Maintenance',
    'property_address': 'Mumbai, India',
    'unit_number': '501',
    'category': 'Plumbing',
    'is_emergency': '',  # Not checked
    'description': 'Water leaking from ceiling in bedroom',
    'preferred_access_time': 'Weekend between 10 to 4 pm',
    'service_context': 'Property Maintenance',  # From hidden field
}

# Add CSRF token to POST data
if csrf_token:
    data['csrfmiddlewaretoken'] = csrf_token

resp = c.post('/submit/maintenance/', data, follow=True, HTTP_HOST='example.com')
after_count = MaintenanceRequest.objects.count()

print(f'POST Status: {resp.status_code}')
print(f'Requests created: {after_count - before_count}')

content_post = resp.content.decode('utf-8')

# Check if we got success or error
if 'thank_you' in resp.request.get('PATH_INFO', '') or after_count > before_count:
    print('\n✓ FORM SUBMITTED SUCCESSFULLY!')
    new_req = MaintenanceRequest.objects.order_by('-submitted_at').first()
    if new_req:
        print(f'  Full Name: {new_req.full_name}')
        print(f'  Email: {new_req.email}')
        print(f'  Service: {new_req.get_service_required_display()}')
        print(f'  Property: {new_req.property_address}')
else:
    print('\n✗ FORM SUBMISSION FAILED')
    print('Checking for error messages in response...')
    
    # Look for error text in the form
    if 'Please fix the highlighted fields' in content_post:
        print('✗ Django form validation errors detected')
        # Try to extract which fields have errors
        error_pattern = r'<li>([^<]+)</li>'
        errors = re.findall(error_pattern, content_post)
        if errors:
            print(f'  Errors found:')
            for error in errors[:5]:  # Show first 5 errors
                print(f'    - {error}')
    elif 'error' in content_post.lower():
        print('✗ Error message in response')
        # Extract error snippets
        error_start = content_post.lower().find('error')
        print(f'  {content_post[max(0,error_start-50):error_start+100]}')
