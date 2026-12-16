import unittest
from unittest import mock

from shop.checkout import PRICES, checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)


if __name__ == "__main__":
    unittest.main()


class MemberTest(unittest.TestCase):
    def test_member_gets_15_percent_off_products(self):  # AC-4
        r = checkout([("tee", 3)], member=True)
        self.assertEqual(r["discount"], 1125)
        self.assertEqual(r["total"], 6375)

    def test_non_member_gets_no_discount(self):  # AC-2
        self.assertEqual(checkout([("tee", 3)])["discount"], 0)

    def test_discount_applies_at_exactly_2000(self):  # AC-5
        self.assertEqual(checkout([("poster", 2)], member=True)["discount"], 300)

    def test_member_below_2000_pays_full_price(self):  # AC-6
        r = checkout([("mug", 1)], member=True)
        self.assertEqual(r["discount"], 0)
        self.assertEqual(r["total"], 1695)

    def test_discount_rounds_down_to_the_cent(self):  # AC-8
        with mock.patch.dict(PRICES, {"odd": 2001}):
            self.assertEqual(checkout([("odd", 1)], member=True)["discount"], 300)
        with mock.patch.dict(PRICES, {"odd": 2005}):  # 300.75 must not round up
            self.assertEqual(checkout([("odd", 1)], member=True)["discount"], 300)

    def test_shipping_does_not_count_toward_threshold(self):  # AC-6
        with mock.patch.dict(PRICES, {"odd": 1999}):
            self.assertEqual(checkout([("odd", 1)], member=True)["discount"], 0)
