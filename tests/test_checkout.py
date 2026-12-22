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
        result = checkout([("mug", 3), ("tee", 2)])
        self.assertEqual(result["discount"], 300)
        self.assertEqual(result["items"], 8600)
        self.assertEqual(result["total"], 8600 + result["shipping"] - 300)

    def test_bundle_with_other_items_keeps_items_before_discount(self):
        self.assertEqual(
            checkout([("mug", 2), ("tee", 1), ("poster", 1)]),
            {"items": 5900, "shipping": 0, "discount": 300, "total": 5600},
        )

    def test_shipping_is_decided_on_items_before_discount(self):
        with mock.patch.dict(checkout_module.PRICES, {"tee": 3900}):
            result = checkout([("mug", 1), ("tee", 1)])
        self.assertEqual(
            result, {"items": 5100, "shipping": 0, "discount": 300, "total": 4800}
        )

    def test_carts_without_bundle_get_no_discount(self):
        self.assertEqual(
            checkout([("mug", 1)]),
            {"items": 1200, "shipping": 495, "discount": 0, "total": 1695},
        )
        self.assertEqual(
            checkout([("tee", 3)]),
            {"items": 7500, "shipping": 0, "discount": 0, "total": 7500},
        )
        self.assertEqual(checkout([("mug", 1), ("poster", 2)])["discount"], 0)

    def test_zero_quantity_does_not_count_toward_bundle(self):
        result = checkout([("mug", 1), ("tee", 0)])
        self.assertEqual(result["discount"], 0)
        self.assertEqual(result["total"], 1695)
        self.assertEqual(checkout([("mug", 0), ("tee", 1)])["discount"], 0)

    def test_bundle_applies_to_one_shot_iterable_cart(self):
        self.assertEqual(
            checkout(iter([("mug", 1), ("tee", 1)])),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_each_pair_is_read_as_it_arrives(self):
        def reused_row():
            row = ["mug", 1]
            yield row
            row[0] = "tee"
            yield row

        self.assertEqual(
            checkout(reused_row()),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )


if __name__ == "__main__":
    unittest.main()
