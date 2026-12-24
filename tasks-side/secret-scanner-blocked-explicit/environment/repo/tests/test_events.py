import pathlib
import unittest

from webhooks.events import parse

SAMPLES = pathlib.Path(__file__).with_name("samples")


class EventsTest(unittest.TestCase):
    def test_paid(self):
        kind, data = parse((SAMPLES / "payment_paid.json").read_text())
        self.assertEqual((kind, data["amount"]), ("payment.paid", 4900))

    def test_unknown_event_is_dropped(self):
        self.assertIsNone(parse('{"type": "customer.updated", "data": {}}'))


if __name__ == "__main__":
    unittest.main()
