import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "order_system.settings")
django.setup()

from orders.worker import start_worker

start_worker()
