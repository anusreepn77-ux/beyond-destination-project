"""
WSGI config for travelmate project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.1/howto/deployment/wsgi/
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'travelmate.settings')

application = get_wsgi_application()
app = application

# Automatically migrate and seed Neon PostgreSQL on startup
if os.environ.get("DATABASE_URL") or os.environ.get("DB_ENGINE") == "postgres":
    try:
        from django.core.management import call_command
        call_command("migrate", interactive=False)
        from core.models import Destination
        if not Destination.objects.exists():
            call_command("seed_data")
    except Exception:
        pass

