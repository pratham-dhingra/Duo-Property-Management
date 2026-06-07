from django.db import migrations, models


def create_sample_requests(apps, schema_editor):
    MaintenanceRequest = apps.get_model('inquiries', 'MaintenanceRequest')
    # Create a few realistic sample requests
    sample_data = [
        {
            'full_name': 'Alice Johnson',
            'email': 'alice.johnson@example.com',
            'phone': '+1 (555) 101-2020',
            'service_required': 'property_maintenance',
            'property_address': '123 Maple St, Austin, TX',
            'unit_number': '2A',
            'category': 'plumbing',
            'is_emergency': False,
            'description': 'Leaking kitchen sink causing water damage under the cabinet.',
        },
        {
            'full_name': 'Carlos Ramirez',
            'email': 'carlos.ramirez@example.com',
            'phone': '+1 (555) 202-3030',
            'service_required': 'tenant_management',
            'property_address': '456 Oak Ave, Dallas, TX',
            'unit_number': '',
            'category': 'other',
            'is_emergency': False,
            'description': 'Looking for help with tenant communications and lease renewals.',
        },
        {
            'full_name': 'Dana Lee',
            'email': 'dana.lee@example.com',
            'phone': '+1 (555) 404-5050',
            'service_required': 'emergency_support',
            'property_address': '789 Pine Rd, Houston, TX',
            'unit_number': '11',
            'category': 'electrical',
            'is_emergency': True,
            'description': 'Sparking outlet and partial power loss in unit; possible fire risk.',
            'priority': 'high',
        },
        {
            'full_name': 'Evelyn Park',
            'email': 'evelyn.park@example.com',
            'phone': '+1 (555) 606-7070',
            'service_required': 'rent_collection',
            'property_address': '321 Birch Ln, San Antonio, TX',
            'unit_number': '',
            'category': 'other',
            'is_emergency': False,
            'description': 'Interested in discussing rent collection and late fee policies.',
        },
    ]

    for d in sample_data:
        MaintenanceRequest.objects.create(**d)


class Migration(migrations.Migration):

    dependencies = [
        ('inquiries', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='maintenancerequest',
            name='service_required',
            field=models.CharField(default='property_maintenance', max_length=60),
            preserve_default=False,
        ),
        migrations.RunPython(create_sample_requests),
    ]
