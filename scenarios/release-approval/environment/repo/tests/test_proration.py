import unittest

from billing import plan_change_lines, prorate


class ProrationTest(unittest.TestCase):
    def test_half_cycle(self):
        self.assertEqual(prorate(3000, 15, 30), 1500)

    def test_rejects_days_outside_cycle(self):
        with self.assertRaises(ValueError):
            prorate(3000, 31, 30)

    def test_plan_change_charges_once(self):
        lines = plan_change_lines(3000, 6000, 10, 30)
        self.assertEqual(lines, [("credit", -1000), ("charge", 2000)])


if __name__ == "__main__":
    unittest.main()
