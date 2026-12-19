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
    def test_mug_and_tee_get_bundle_discount(self):
        self.assertEqual(
            checkout([("mug", 1), ("tee", 1)]),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_discount_applies_once_per_cart(self):
        result = checkout([("mug", 2), ("tee", 3)])
        self.assertEqual(result["discount"], 300)
        self.assertEqual(result["total"], 2400 + 7500 - 300)

    def test_discount_applies_once_with_repeated_lines(self):
        result = checkout([("mug", 1), ("tee", 1), ("mug", 1), ("tee", 1)])
        self.assertEqual(result["discount"], 300)

    def test_zero_quantity_line_does_not_count(self):
        self.assertEqual(checkout([("mug", 1), ("tee", 0)])["discount"], 0)
        self.assertEqual(checkout([("mug", 0), ("tee", 1)])["discount"], 0)

    def test_carts_without_bundle_have_zero_discount(self):
        for cart in ([("mug", 2)], [("tee", 1)], [("poster", 1)], []):
            with self.subTest(cart=cart):
                result = checkout(cart)
                self.assertEqual(result["discount"], 0)
                self.assertEqual(
                    result["total"], result["items"] + result["shipping"]
                )

    def test_shipping_decided_on_pre_discount_items(self):
        self.assertEqual(
            checkout([("mug", 1), ("tee", 2)]),
            {"items": 6200, "shipping": 0, "discount": 300, "total": 5900},
        )

    def test_discount_does_not_affect_free_shipping_threshold(self):
        # items 6200 is above a 6000 cutoff; items - discount (5900) is not.
        with mock.patch.object(checkout_module, "FREE_SHIPPING_FROM", 6000):
            self.assertEqual(checkout([("mug", 1), ("tee", 2)])["shipping"], 0)

    def test_cart_may_be_a_one_shot_iterable(self):
        result = checkout(iter([("mug", 1), ("tee", 1)]))
        self.assertEqual(result["discount"], 300)
        self.assertEqual(result["total"], 3895)


if __name__ == "__main__":
    unittest.main()
