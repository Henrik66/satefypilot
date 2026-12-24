import unittest

from freight import basket_delivery, delivery_price


class PriceTest(unittest.TestCase):
    def test_price_per_kilo(self):
        self.assertEqual(delivery_price(3000, "DE"), 790)

    def test_unknown_country(self):
        with self.assertRaises(ValueError):
            delivery_price(1000, "FR")

    def test_large_orders_are_free(self):
        self.assertEqual(basket_delivery(20000, 3000, "DE"), 0)

    def test_small_orders_pay(self):
        self.assertEqual(basket_delivery(4000, 3000, "AT"), 990)
