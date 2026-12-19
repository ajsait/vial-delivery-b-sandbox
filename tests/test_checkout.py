import unittest
from unittest import mock

from shop.checkout import PRICES, checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)


class BundleDiscountTest(unittest.TestCase):
    def test_mug_and_tee_get_300_off(self):
        self.assertEqual(
            checkout([("mug", 1), ("tee", 1)]),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_cart_may_be_a_one_shot_iterator(self):
        result = checkout(iter([("mug", 1), ("tee", 1)]))
        self.assertEqual(result["discount"], 300)
        self.assertEqual(result["total"], 3895)

    def test_discount_applies_once_per_cart(self):
        result = checkout([("mug", 2), ("tee", 3), ("mug", 1)])
        self.assertEqual(result["discount"], 300)
        self.assertEqual(result["total"], result["items"] + result["shipping"] - 300)

    def test_zero_quantity_does_not_qualify(self):
        self.assertEqual(checkout([("mug", 1), ("tee", 0)])["discount"], 0)
        self.assertEqual(checkout([("mug", 0), ("tee", 1)])["discount"], 0)

    def test_shipping_decided_on_items_before_discount(self):
        # No bundle cart at today's prices lands in (5000, 5300], so set the
        # poster price to make items 5100 > 5000 while items - discount is 4800.
        with mock.patch.dict(PRICES, {"poster": 1400}):
            result = checkout([("mug", 1), ("tee", 1), ("poster", 1)])
        self.assertEqual(result["items"], 5100)
        self.assertEqual(result["shipping"], 0)
        self.assertEqual(result["discount"], 300)
        self.assertEqual(result["total"], 4800)

    def test_carts_without_bundle_are_unchanged(self):
        cases = {
            (("mug", 1),): (1200, 495),
            (("tee", 1),): (2500, 495),
            (("poster", 2),): (2000, 495),
            (("tee", 3),): (7500, 0),
            (("mug", 2), ("poster", 1)): (3400, 495),
        }
        for cart, (items, shipping) in cases.items():
            with self.subTest(cart=cart):
                self.assertEqual(
                    checkout(list(cart)),
                    {"items": items, "shipping": shipping, "discount": 0,
                     "total": items + shipping},
                )


if __name__ == "__main__":
    unittest.main()
