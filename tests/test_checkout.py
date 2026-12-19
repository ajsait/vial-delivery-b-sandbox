import unittest
from unittest import mock

from shop import checkout as checkout_module
from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)


class BundleDiscountTest(unittest.TestCase):
    def test_mug_and_tee_get_discount(self):
        self.assertEqual(
            checkout([("mug", 1), ("tee", 1)]),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_discount_applies_once_per_cart(self):
        self.assertEqual(checkout([("mug", 3), ("tee", 2)])["discount"], 300)

    def test_carts_without_bundle_are_unchanged(self):
        self.assertEqual(
            checkout([("mug", 1)]),
            {"items": 1200, "shipping": 495, "discount": 0, "total": 1695},
        )
        self.assertEqual(
            checkout([("tee", 3)]),
            {"items": 7500, "shipping": 0, "discount": 0, "total": 7500},
        )
        self.assertEqual(checkout([])["discount"], 0)

    def test_zero_quantity_line_does_not_qualify(self):
        self.assertEqual(checkout([("mug", 1), ("tee", 0)])["discount"], 0)
        self.assertEqual(checkout([("mug", 0), ("tee", 1)])["discount"], 0)

    def test_bundle_detected_in_one_shot_iterable(self):
        self.assertEqual(checkout(iter([("mug", 1), ("tee", 1)]))["total"], 3895)

    def test_bundle_with_free_shipping(self):
        self.assertEqual(
            checkout([("mug", 3), ("tee", 1)]),
            {"items": 6100, "shipping": 0, "discount": 300, "total": 5800},
        )

    def test_bundle_below_free_shipping(self):
        self.assertEqual(
            checkout([("mug", 2), ("tee", 1)]),
            {"items": 4900, "shipping": 495, "discount": 300, "total": 5095},
        )

    def test_shipping_is_decided_on_pre_discount_items(self):
        # items 3700 is above the threshold; items - discount (3400) is not.
        with mock.patch.object(checkout_module, "FREE_SHIPPING_FROM", 3500):
            result = checkout([("mug", 1), ("tee", 1)])
        self.assertEqual(result["items"], 3700)
        self.assertEqual(result["shipping"], 0)
        self.assertEqual(result["total"], 3400)


if __name__ == "__main__":
    unittest.main()
