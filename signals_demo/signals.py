import threading
import time

from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import Item, AuditLog

# Shared scratchpad the tests inspect.
EVENTS = []          # order of execution (Q1)
THREAD_IDS = {}      # thread ids seen (Q2)


@receiver(post_save, sender=Item)
def item_saved(sender, instance, created, **kwargs):
    # Q1: record order + simulate slow work
    EVENTS.append("handler: start")
    time.sleep(2)
    EVENTS.append("handler: end")

    # Q2: record which thread the handler runs in
    THREAD_IDS["handler"] = threading.get_ident()

    # Q3: write to the DB from inside the handler
    AuditLog.objects.create(message=f"Item {instance.name} saved")
