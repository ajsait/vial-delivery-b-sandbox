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
        self.assertEqual(checkout([("mug", 3), ("tee", 2)])["discount"], 300)
        result = checkout([("mug", 3), ("tee", 2), ("mug", 1)])
        self.assertEqual(result["discount"], 300)
        self.assertEqual(result["total"], 9800 + 0 - 300)

    def test_bundle_discount_applies_to_one_pass_iterable_cart(self):
        result = checkout(iter([("mug", 1), ("tee", 1)]))
        self.assertEqual(result["discount"], 300)
        self.assertEqual(result["total"], 3895)

    def test_bundle_discount_applies_when_iterator_reuses_a_row(self):
        def rows():
            row = ["mug", 1]
            yield row
            row[0] = "tee"
            yield row

        self.assertEqual(
            checkout(rows()),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_items_is_subtotal_before_discount_and_free_shipping_kept(self):
        self.assertEqual(
            checkout([("mug", 1), ("tee", 1), ("poster", 2)]),
            {"items": 5700, "shipping": 0, "discount": 300, "total": 5400},
        )

    def test_shipping_is_decided_on_items_before_discount(self):
        # items 3700 is above the threshold; items - discount (3400) is not.
        with mock.patch.object(checkout_module, "FREE_SHIPPING_FROM", 3500):
            result = checkout([("mug", 1), ("tee", 1)])
        self.assertEqual(result["shipping"], 0)
        self.assertEqual(result["total"], 3400)

    def test_carts_without_bundle_get_zero_discount_and_same_totals(self):
        cases = {
            "mug only": ([("mug", 2)], 2400, 495),
            "tee only": ([("tee", 3)], 7500, 0),
            "mug and poster": ([("mug", 1), ("poster", 1)], 2200, 495),
            "tee with zero mugs": ([("tee", 1), ("mug", 0)], 2500, 495),
            "mug with zero tees": ([("mug", 1), ("tee", 0)], 1200, 495),
            "empty": ([], 0, 495),
        }
        for name, (cart, items, shipping) in cases.items():
            with self.subTest(name):
                self.assertEqual(
                    checkout(cart),
                    {
                        "items": items,
                        "shipping": shipping,
                        "discount": 0,
                        "total": items + shipping,
                    },
                )


if __name__ == "__main__":
    unittest.main()
