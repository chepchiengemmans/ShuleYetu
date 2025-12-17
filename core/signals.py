from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from .models import *

@receiver(post_save)
def log_save(sender, instance, created, **kwargs):
    if sender._meta.app_label == 'core' and sender.__name__ != 'AuditLog':
        AuditLog.objects.create(
            user=getattr(instance, 'created_by', None),
            action='Created' if created else 'Updated',
            model_name=sender.__name__,
            ip_address='0.0.0.0'  # Replace with request.META['REMOTE_ADDR'] in views
        )

@receiver(post_delete)
def log_delete(sender, instance, **kwargs):
    if sender._meta.app_label == 'core' and sender.__name__ != 'AuditLog':
        AuditLog.objects.create(
            user=getattr(instance, 'created_by', None),
            action='Deleted',
            model_name=sender.__name__,
            ip_address='0.0.0.0'
        )
