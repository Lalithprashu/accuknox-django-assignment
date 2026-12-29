import threading

from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import DemoRecord, SignalLog


@receiver(post_save, sender=DemoRecord)
def demo_record_post_save(sender, instance, created, **kwargs):
    print(
        "Receiver executed:",
        f"thread_id={threading.get_ident()}",
        f"created={created}",
    )
    # This write joins the active transaction on this database connection.
    SignalLog.objects.create(message=f"Signal received for {instance.name}")
