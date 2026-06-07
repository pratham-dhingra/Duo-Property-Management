"""Create or update the default Django superuser non-interactively.

Reads credentials from environment variables so secrets never appear on the
command line:

    DJANGO_SUPERUSER_USERNAME (default: 'admin')
    DJANGO_SUPERUSER_EMAIL    (default: 'admin@example.com')
    DJANGO_SUPERUSER_PASSWORD (required — no default)

Usage:
    python manage.py bootstrap_admin

Safe to run repeatedly: existing user's password and email are updated.
"""
import os

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError


class Command(BaseCommand):
    help = 'Create or update a Django superuser from environment variables.'

    def handle(self, *args, **opts):
        User = get_user_model()
        username = os.environ.get('DJANGO_SUPERUSER_USERNAME', 'admin')
        email = os.environ.get('DJANGO_SUPERUSER_EMAIL', 'admin@example.com')
        password = os.environ.get('DJANGO_SUPERUSER_PASSWORD')

        if not password:
            raise CommandError(
                'DJANGO_SUPERUSER_PASSWORD env var is required. '
                'Refusing to create a superuser without an explicit password.'
            )

        user, created = User.objects.get_or_create(
            username=username,
            defaults={'email': email, 'is_staff': True, 'is_superuser': True},
        )
        user.email = email
        user.is_staff = True
        user.is_superuser = True
        user.set_password(password)
        user.save()

        action = 'created' if created else 'updated'
        self.stdout.write(self.style.SUCCESS(
            f'Superuser {action}: {username}'
        ))
