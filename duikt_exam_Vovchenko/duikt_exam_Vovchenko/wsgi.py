import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'duikt_exam_Vovchenko.settings')
application = get_wsgi_application()
