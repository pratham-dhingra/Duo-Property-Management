import os
import django
import sys

# Ensure project root is on sys.path so `config` can be imported
sys.path.insert(0, os.path.abspath(os.path.dirname(os.path.dirname(__file__))))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
# Force DEBUG on for local template rendering to avoid manifest/static storage errors
os.environ['DJANGO_DEBUG'] = '1'
django.setup()

from django.test import Client
c = Client()
r = c.get('/request-service/?service=Property+Maintenance', HTTP_HOST='example.com', follow=True)
print('Status:', getattr(r, 'status_code', 'unknown'))
content = r.content.decode('utf-8')
print('Contains service_required field:', 'name="service_required"' in content)
start = content.find('name="service_required"')
print(content[start-120:start+120] if start != -1 else content[:240])
