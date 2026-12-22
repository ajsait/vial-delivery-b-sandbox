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

    def test_discount_applies_once_per_cart(self):
        result = checkout([("mug", 3), ("tee", 2)])
        self.assertEqual(result["discount"], 300)
        self.assertEqual(result["items"], 8600)
        self.assertEqual(result["total"], 8600 + 0 - 300)

    def test_bundle_from_one_pass_iterable(self):
        result = checkout(iter([("mug", 1), ("tee", 1)]))
        self.assertEqual(result["discount"], 300)
        self.assertEqual(result["total"], 3895)

    def test_rows_priced_as_yielded(self):
        def rows():
            row = ["mug", 1]
            yield row
            row[:] = ["tee", 1]
            yield row

        self.assertEqual(
            checkout(rows()),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_quantities_summed_across_lines(self):
        self.assertEqual(
            checkout([("mug", 1), ("tee", 1), ("mug", 0)])["discount"], 300
        )
        self.assertEqual(
            checkout([("tee", 1), ("mug", 0), ("mug", 1)])["discount"], 300
        )

    def test_shipping_decided_on_pre_discount_items(self):
        # No bundle cart at current prices has items in 5001..5300, so patch a
        # price: items 5100 ships free even though items - discount is 4800.
        with mock.patch.dict(PRICES, {"poster": 1400}):
            result = checkout([("mug", 1), ("tee", 1), ("poster", 1)])
        self.assertEqual(
            result,
            {"items": 5100, "shipping": 0, "discount": 300, "total": 4800},
        )

    def test_bundle_cart_at_or_below_threshold_pays_shipping(self):
        result = checkout([("mug", 1), ("tee", 1), ("poster", 1)])
        self.assertEqual(result["items"], 4700)
        self.assertEqual(result["shipping"], 495)
        self.assertEqual(result["total"], 4700 + 495 - 300)

    def test_carts_without_bundle_unchanged(self):
        cases = {
            (("mug", 1),): (1200, 495),
            (("tee", 3),): (7500, 0),
            (("tee", 2),): (5000, 495),
            (("mug", 2), ("poster", 1)): (3400, 495),
            (("tee", 1), ("poster", 3)): (5500, 0),
            (("mug", 1), ("tee", 0)): (1200, 495),
            (("mug", 0), ("tee", 1)): (2500, 495),
            (): (0, 495),
        }
        for cart, (items, shipping) in cases.items():
            with self.subTest(cart=cart):
                self.assertEqual(
                    checkout(list(cart)),
                    {
                        "items": items,
                        "shipping": shipping,
                        "discount": 0,
                        "total": items + shipping,
                    },
                )


if __name__ == "__main__":
    unittest.main()
