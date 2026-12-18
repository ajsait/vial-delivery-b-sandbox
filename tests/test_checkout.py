import unittest
from unittest import mock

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

    def test_member_discount_applies_from_2000_cents(self):
        r = checkout([("poster", 2)], member=True)
        self.assertEqual(r["discount"], 300)
        self.assertEqual(r["total"], 2195)

    def test_member_pays_full_price_below_2000_cents(self):
        r = checkout([("mug", 1)], member=True)
        self.assertEqual(r["discount"], 0)
        self.assertEqual(r["total"], 1695)

    def test_member_discount_rounds_down_to_the_cent(self):
        with mock.patch.dict("shop.checkout.PRICES", {"odd": 1999, "odd2": 2001, "odd3": 2004}):
            self.assertEqual(checkout([("odd", 1)], member=True)["discount"], 0)
            self.assertEqual(checkout([("odd2", 1)], member=True)["discount"], 300)
            self.assertEqual(checkout([("odd3", 1)], member=True)["discount"], 300)
