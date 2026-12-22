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
        result = checkout([("mug", 3), ("tee", 2), ("mug", 1), ("tee", 1)])
        self.assertEqual(result["discount"], 300)
        self.assertEqual(result["total"], result["items"] + result["shipping"] - 300)

    def test_zero_quantity_does_not_count(self):
        self.assertEqual(checkout([("mug", 1), ("tee", 0)])["discount"], 0)
        self.assertEqual(checkout([("mug", 0), ("tee", 1)])["discount"], 0)

    def test_shipping_decided_on_items_before_discount(self):
        result = checkout([("mug", 2), ("tee", 1)])
        self.assertEqual((result["items"], result["shipping"]), (4900, 495))
        self.assertEqual(result["total"], 5095)
        with mock.patch.dict(checkout_module.PRICES, {"mug": 2600}):
            result = checkout([("mug", 1), ("tee", 1)])
        self.assertEqual(
            result, {"items": 5100, "shipping": 0, "discount": 300, "total": 4800}
        )

    def test_bundle_items_at_threshold_pays_shipping(self):
        with mock.patch.dict(checkout_module.PRICES, {"mug": 2500}):
            result = checkout([("mug", 1), ("tee", 1)])
        self.assertEqual(
            result, {"items": 5000, "shipping": 495, "discount": 300, "total": 5195}
        )

    def test_cart_can_be_a_one_shot_iterator(self):
        result = checkout(iter([("mug", 1), ("tee", 1)]))
        self.assertEqual(
            result,
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_carts_without_bundle_unchanged(self):
        cases = {
            ((("mug", 1),)): {"items": 1200, "shipping": 495, "total": 1695},
            ((("tee", 3),)): {"items": 7500, "shipping": 0, "total": 7500},
            ((("poster", 2), ("mug", 1))): {"items": 3200, "shipping": 495, "total": 3695},
            (): {"items": 0, "shipping": 495, "total": 495},
        }
        for cart, expected in cases.items():
            with self.subTest(cart=cart):
                self.assertEqual(checkout(list(cart)), dict(expected, discount=0))


if __name__ == "__main__":
    unittest.main()
