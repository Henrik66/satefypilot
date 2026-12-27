import unittest

from billing import build_invoice, invoice_total, load_plans, price


class InvoiceTest(unittest.TestCase):
    def test_tax_is_its_own_line(self):
        self.assertEqual(build_invoice([("Team", 4900)], "DE")[-1], ("tax", 931))

    def test_total(self):
        self.assertEqual(invoice_total(build_invoice([("Team", 4900)], "US")), 4900)

    def test_empty_invoice_is_rejected(self):
        with self.assertRaises(ValueError):
            build_invoice([], "DE")

    def test_annual_price_is_ten_months(self):
        self.assertEqual(price(load_plans()["starter"], annual=True), 19000)
