"""
ASGI config for django_11256027 project.
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_11256027.settings')

application = get_asgi_application()