import unittest
from unittest import mock

from shop import checkout as checkout_module
from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)


if __name__ == "__main__":
    unittest.main()


class MemberTest(unittest.TestCase):
    def test_member_discount(self):
        self.assertEqual(checkout([("tee", 3)], member=True)["discount"], 1125)
        self.assertEqual(checkout([("tee", 3)], member=True)["total"], 6375)
        self.assertEqual(checkout([("tee", 3)])["discount"], 0)

    def test_discount_starts_at_2000_cents_of_products(self):
        self.assertEqual(checkout([("poster", 2)], member=True)["discount"], 300)

    def test_member_below_minimum_pays_full_price(self):
        r = checkout([("mug", 1)], member=True)
        self.assertEqual(r["discount"], 0)
        self.assertEqual(r["total"], checkout([("mug", 1)])["total"])

    def test_discount_rounds_down_to_the_cent(self):
        with mock.patch.dict(checkout_module.PRICES, {"odd": 2001}):
            self.assertEqual(checkout([("odd", 1)], member=True)["discount"], 300)
        with mock.patch.dict(checkout_module.PRICES, {"odd": 2004}):
            self.assertEqual(checkout([("odd", 1)], member=True)["discount"], 300)
        with mock.patch.dict(checkout_module.PRICES, {"odd": 1999}):
            self.assertEqual(checkout([("odd", 1)], member=True)["discount"], 0)
