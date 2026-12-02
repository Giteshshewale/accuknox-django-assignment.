from django.db import models


class Item(models.Model):
    name = models.CharField(max_length=50)


class AuditLog(models.Model):
    """Row written by the signal handler (used in Q3)."""
    message = models.CharField(max_length=100)
