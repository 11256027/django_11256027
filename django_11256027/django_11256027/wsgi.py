"""
WSGI config for django_11256027 project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_11256027.settings')

application = get_wsgi_application()