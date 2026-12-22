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
        result = checkout([("mug", 2), ("tee", 2), ("mug", 1)])
        self.assertEqual(result["discount"], 300)
        self.assertEqual(result["total"], 8600 + 0 - 300)

    def test_zero_quantity_line_does_not_count(self):
        self.assertEqual(
            checkout([("mug", 1), ("tee", 0)]),
            {"items": 1200, "shipping": 495, "discount": 0, "total": 1695},
        )

    def test_shipping_decided_on_items_before_discount(self):
        # No bundle cart has items in (5000, 5300] at current prices,
        # so raise the mug price.
        with mock.patch.dict(checkout_module.PRICES, {"mug": 1300}):
            self.assertEqual(
                checkout([("mug", 2), ("tee", 1)]),
                {"items": 5100, "shipping": 0, "discount": 300, "total": 4800},
            )

    def test_cart_may_be_an_iterator(self):
        self.assertEqual(
            checkout(iter([("mug", 1), ("tee", 1)])),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_cart_may_reuse_a_mutable_line(self):
        def lines():
            line = ["mug", 1]
            yield line
            line[0] = "tee"
            yield line

        self.assertEqual(
            checkout(lines()),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_carts_without_bundle_are_unchanged(self):
        cases = {
            (): {"items": 0, "shipping": 495, "discount": 0, "total": 495},
            (("mug", 3),): {"items": 3600, "shipping": 495, "discount": 0, "total": 4095},
            (("tee", 3),): {"items": 7500, "shipping": 0, "discount": 0, "total": 7500},
            (("poster", 2), ("tee", 1)): {"items": 4500, "shipping": 495, "discount": 0, "total": 4995},
        }
        for cart, expected in cases.items():
            with self.subTest(cart=cart):
                self.assertEqual(checkout(list(cart)), expected)


if __name__ == "__main__":
    unittest.main()
