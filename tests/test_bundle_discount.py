import unittest
from unittest import mock

from shop import checkout as checkout_module
from shop.checkout import checkout


class BundleDiscountTest(unittest.TestCase):
    def test_mug_and_tee_get_discount(self):
        self.assertEqual(
            checkout([("mug", 1), ("tee", 1)]),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_one_shot_iterator_cart_gets_discount(self):
        self.assertEqual(
            checkout(iter([("mug", 1), ("tee", 1)])),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_rows_are_read_as_they_are_yielded(self):
        def reused_row_cart():
            row = ["mug", 1]
            yield row
            row[:] = ["tee", 1]
            yield row

        self.assertEqual(
            checkout(reused_row_cart()),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_discount_applies_once_per_cart(self):
        result = checkout([("mug", 3), ("tee", 2), ("mug", 1)])
        self.assertEqual(result["discount"], 300)
        self.assertEqual(result["total"], result["items"] + result["shipping"] - 300)

    def test_zero_quantity_does_not_qualify(self):
        self.assertEqual(checkout([("mug", 1), ("tee", 0)])["discount"], 0)
        self.assertEqual(checkout([("mug", 0), ("tee", 2)])["discount"], 0)

    def test_carts_without_bundle_unchanged(self):
        cases = {
            (("mug", 1),): (1200, 495),
            (("tee", 3),): (7500, 0),
            (("poster", 2),): (2000, 495),
            (("mug", 2), ("poster", 1)): (3400, 495),
            (): (0, 495),
        }
        for cart, (items, shipping) in cases.items():
            with self.subTest(cart=cart):
                self.assertEqual(
                    checkout(list(cart)),
                    {"items": items, "shipping": shipping, "discount": 0,
                     "total": items + shipping},
                )

    def test_items_is_pre_discount_and_free_shipping_bundle(self):
        self.assertEqual(
            checkout([("mug", 1), ("tee", 1), ("poster", 2)]),
            {"items": 5700, "shipping": 0, "discount": 300, "total": 5400},
        )

    def test_shipping_decided_on_pre_discount_items(self):
        # items 5100 > 5000 ships free even though items - discount is 4800.
        with mock.patch.dict(checkout_module.PRICES, {"poster": 1400}):
            result = checkout([("mug", 1), ("tee", 1), ("poster", 1)])
        self.assertEqual(
            result, {"items": 5100, "shipping": 0, "discount": 300, "total": 4800}
        )


if __name__ == "__main__":
    unittest.main()
