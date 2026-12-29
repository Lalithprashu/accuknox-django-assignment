from django.test import TestCase

from .models import DemoRecord, SignalLog
from .rectangle import Rectangle


class RectangleTests(TestCase):
    def test_rectangle_is_iterable_in_required_order(self):
        self.assertEqual(
            list(Rectangle(10, 5)),
            [{"length": 10}, {"width": 5}],
        )

    def test_rectangle_requires_integers(self):
        with self.assertRaises(TypeError):
            Rectangle("10", 5)


class SignalTransactionTests(TestCase):
    def test_signal_log_is_created_when_record_is_saved(self):
        record = DemoRecord.objects.create(name="test")
        self.assertTrue(
            SignalLog.objects.filter(message=f"Signal received for {record.name}").exists()
        )
