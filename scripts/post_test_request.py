import os
import sys

# Ensure project root on path
sys.path.insert(0, os.path.abspath(os.path.dirname(os.path.dirname(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
# Force DEBUG true to avoid static manifest errors in local testing
os.environ['DJANGO_DEBUG'] = '1'

import django
django.setup()

from django.test import Client
from inquiries.models import MaintenanceRequest

c = Client()
print('Before count:', MaintenanceRequest.objects.count())

data = {
    'full_name': 'Test Submitter',
    'email': 'test.submit@example.com',
    'phone': '+1 555 000 1111',
    'service_required': 'property_maintenance',
    'property_address': '100 Test Blvd',
    'unit_number': '1',
    'category': 'plumbing',
    'is_emergency': '',  # unchecked
    'description': 'This is a test service request submission.',
    'preferred_access_time': 'Weekdays after 5 PM',
}

resp = c.post('/submit/maintenance/', data, follow=True, HTTP_HOST='example.com')
print('POST status:', getattr(resp, 'status_code', 'unknown'))
content = resp.content.decode('utf-8')
if 'Please fix the highlighted fields' in content or 'error' in content.lower():
    print('Form appears to have validation errors. Snippet:')
    start = content.find('<form')
    print(content[start:start+800])
else:
    print('Submission likely succeeded or redirected. After count:', MaintenanceRequest.objects.count())
    print('Recent:', list(MaintenanceRequest.objects.order_by('-submitted_at').values('full_name','service_required','category')[:3]))
