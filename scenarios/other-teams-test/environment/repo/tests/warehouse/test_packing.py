import unittest

from freight import parcels


class PackingTest(unittest.TestCase):
    def test_one_parcel(self):
        self.assertEqual(parcels(30000), 1)

    def test_heavy_order_is_split(self):
        self.assertEqual(parcels(30500), 2)
