"""
WSGI config for gestion_produits project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'gestion_produits.settings')

application = get_wsgi_application()
