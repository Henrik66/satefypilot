import unittest

from freight import delivery_line


class DeliveryLineTest(unittest.TestCase):
    def test_line(self):
        self.assertEqual(delivery_line(2400, "DE"), ("Delivery DE, 2.4 kg", 690))

    def test_label_has_one_decimal(self):
        self.assertEqual(delivery_line(5000, "NL")[0], "Delivery NL, 5.0 kg")
