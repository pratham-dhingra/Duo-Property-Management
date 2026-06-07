import os
import sys

sys.path.insert(0, os.path.abspath(os.path.dirname(os.path.dirname(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
os.environ['DJANGO_DEBUG'] = '1'

import django
django.setup()

from django.test import Client

c = Client()
r = c.get('/request-service/?service=Property+Maintenance', HTTP_HOST='example.com')
content = r.content.decode('utf-8')

# Check for autocomplete attributes in the rendered HTML
checks = [
    ('autocomplete="name"', 'full_name autocomplete'),
    ('autocomplete="email"', 'email autocomplete'),
    ('autocomplete="tel"', 'phone autocomplete'),
    ('autocomplete="street-address"', 'property_address autocomplete'),
    ('autocomplete="address-line2"', 'unit_number autocomplete'),
    ('name="service_required"', 'service_required field'),
]

print('Autocomplete attributes in rendered form:')
for check, label in checks:
    found = check in content
    status = '✓' if found else '✗'
    print(f'  {status} {label}')
