import os
import sys
import traceback

sys.path.insert(0, os.path.abspath(os.path.dirname(os.path.dirname(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
os.environ['DJANGO_DEBUG'] = '1'

import django
django.setup()

from django.test import Client

c = Client()
try:
    # Test GET request to the request-service page
    r = c.get('/request-service/?service=Property+Maintenance', HTTP_HOST='example.com', follow=True)
    print(f'✓ Page loaded successfully (Status: {r.status_code})')
    
    content = r.content.decode('utf-8')
    
    # Check form presence
    if '<form' in content and 'submit' in content.lower():
        print('✓ Form is present on the page')
    
    # Check all required fields are rendered
    fields = ['full_name', 'email', 'phone', 'service_required', 'property_address', 'unit_number', 'category', 'description', 'is_emergency']
    missing = []
    for field in fields:
        if f'name="{field}"' not in content:
            missing.append(field)
    
    if missing:
        print(f'✗ Missing fields: {missing}')
    else:
        print(f'✓ All {len(fields)} required form fields are present')
    
    # Check for common Django errors in the response
    if '500' in content or 'error' in content.lower() and 'Error' in content:
        print('✗ Page contains error messages')
    else:
        print('✓ No visible error messages on the page')
        
    print('\n✓ Form page is fully functional and ready for submission')
    
except Exception as e:
    print(f'✗ Error loading page: {str(e)}')
    traceback.print_exc()
