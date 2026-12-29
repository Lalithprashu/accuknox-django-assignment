import threading

from django.core.management.base import BaseCommand
from django.db import transaction

from assignment.models import DemoRecord, SignalLog


class Command(BaseCommand):
    help = "Demonstrate Django signal sync, thread, and transaction behavior."

    def handle(self, *args, **options):
        DemoRecord.objects.all().delete()
        SignalLog.objects.all().delete()

        self.stdout.write("\\nQ1: synchronous dispatch demonstration")
        self.stdout.write("Calling DemoRecord.objects.create()...")
        DemoRecord.objects.create(name="sync-demo")
        self.stdout.write("The create() call returned. The receiver output above appeared first.")

        self.stdout.write("\\nQ2: thread demonstration")
        caller_thread_id = threading.get_ident()
        self.stdout.write(f"Caller thread ID: {caller_thread_id}")
        self.stdout.write(
            "Compare this with the receiver thread ID printed during the save above."
        )

        self.stdout.write("\\nQ3: transaction rollback demonstration")
        try:
            with transaction.atomic():
                DemoRecord.objects.create(name="rollback-demo")
                self.stdout.write(
                    f"Inside atomic: records={DemoRecord.objects.filter(name='rollback-demo').count()}, "
                    f"logs={SignalLog.objects.filter(message__contains='rollback-demo').count()}"
                )
                raise RuntimeError("Force rollback for demonstration")
        except RuntimeError:
            self.stdout.write("Forced rollback completed.")

        record_count = DemoRecord.objects.filter(name="rollback-demo").count()
        log_count = SignalLog.objects.filter(message__contains="rollback-demo").count()
        self.stdout.write(
            f"After rollback: records={record_count}, signal logs={log_count} (both should be 0)"
        )

        self.stdout.write("\\nSuccessful transaction demonstration")
        with transaction.atomic():
            DemoRecord.objects.create(name="commit-demo")
        self.stdout.write(
            "After commit: "
            f"records={DemoRecord.objects.filter(name='commit-demo').count()}, "
            f"signal logs={SignalLog.objects.filter(message__contains='commit-demo').count()} "
            "(both should be 1)"
        )
