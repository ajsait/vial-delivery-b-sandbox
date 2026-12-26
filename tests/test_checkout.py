import unittest
from unittest.mock import patch

from shop.checkout import PRICES, checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)

    def test_mug_and_tee_get_bundle_discount(self):
        self.assertEqual(
            checkout([("mug", 1), ("tee", 1)]),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_bundle_discount_applies_once_per_cart(self):
        self.assertEqual(
            checkout([("mug", 2), ("tee", 2)]),
            {"items": 7400, "shipping": 0, "discount": 300, "total": 7100},
        )

    def test_zero_quantity_does_not_count_towards_bundle(self):
        self.assertEqual(checkout([("mug", 0), ("tee", 1)])["discount"], 0)
        self.assertEqual(checkout([("mug", 1), ("tee", 0)])["discount"], 0)

    def test_shipping_is_decided_before_the_discount(self):
        # No bundle at current prices has a subtotal from 5001 to 5300, so set one:
        # 5100 before the discount, 4800 after it.
        with patch.dict(PRICES, {"poster": 1400}):
            self.assertEqual(
                checkout([("mug", 1), ("tee", 1), ("poster", 1)]),
                {"items": 5100, "shipping": 0, "discount": 300, "total": 4800},
            )

    def test_carts_without_the_bundle_are_unchanged(self):
        self.assertEqual(
            checkout([("mug", 2), ("poster", 1)]),
            {"items": 3400, "shipping": 495, "discount": 0, "total": 3895},
        )
        self.assertEqual(
            checkout([("tee", 3)]),
            {"items": 7500, "shipping": 0, "discount": 0, "total": 7500},
        )
        self.assertEqual(
            checkout([]),
            {"items": 0, "shipping": 495, "discount": 0, "total": 495},
        )

    def test_cart_is_read_in_one_pass(self):
        def reused_row():
            row = ["mug", 1]
            yield row
            row[0] = "tee"
            yield row

        self.assertEqual(checkout(reused_row())["total"], 3895)
        self.assertEqual(checkout(iter([iter(("mug", 1)), iter(("tee", 1))]))["total"], 3895)


if __name__ == "__main__":
    unittest.main()
