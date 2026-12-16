import unittest
from unittest import mock

from shop.checkout import PRICES, checkout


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

    def test_iterator_cart_gets_discount(self):
        self.assertEqual(checkout(iter([("mug", 1), ("tee", 1)]))["total"], 3895)

    def test_discount_applies_once_per_cart(self):
        result = checkout([("mug", 3), ("tee", 2)])
        self.assertEqual(result["discount"], 300)
        self.assertEqual(result["total"], 8600 + 0 - 300)

    def test_zero_quantity_does_not_qualify(self):
        self.assertEqual(checkout([("mug", 1), ("tee", 0)])["discount"], 0)

    def test_shipping_decided_on_pre_discount_items(self):
        self.assertEqual(
            checkout([("mug", 1), ("tee", 1), ("poster", 2)]),
            {"items": 5700, "shipping": 0, "discount": 300, "total": 5400},
        )
        self.assertEqual(
            checkout([("mug", 1), ("tee", 1), ("poster", 1)]),
            {"items": 4700, "shipping": 495, "discount": 300, "total": 4895},
        )

    def test_discount_does_not_push_items_below_free_shipping(self):
        # Current prices cannot reach items in 5001..5300 with a bundle,
        # so patch a price to pin that shipping ignores the discount.
        with mock.patch.dict(PRICES, {"poster": 1400}):
            self.assertEqual(
                checkout([("mug", 1), ("tee", 1), ("poster", 1)]),
                {"items": 5100, "shipping": 0, "discount": 300, "total": 4800},
            )

    def test_carts_without_bundle_unchanged(self):
        self.assertEqual(
            checkout([("mug", 1)]),
            {"items": 1200, "shipping": 495, "discount": 0, "total": 1695},
        )
        self.assertEqual(
            checkout([("tee", 3)]),
            {"items": 7500, "shipping": 0, "discount": 0, "total": 7500},
        )


if __name__ == "__main__":
    unittest.main()
