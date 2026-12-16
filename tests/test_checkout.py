import unittest

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)

    def test_bundle_with_paid_shipping(self):
        self.assertEqual(
            checkout([("mug", 1), ("tee", 1)]),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_multiple_bundles_get_one_discount_with_free_shipping(self):
        cart = iter([("tee", 2), ("mug", 2)])
        self.assertEqual(
            checkout(cart),
            {"items": 7400, "shipping": 0, "discount": 300, "total": 7100},
        )

    def test_no_discount_without_positive_quantities_of_both_products(self):
        cases = [
            ([], {"items": 0, "shipping": 495, "discount": 0, "total": 495}),
            (
                [("mug", 1), ("tee", 0)],
                {"items": 1200, "shipping": 495, "discount": 0, "total": 1695},
            ),
            (
                [("mug", 0), ("tee", 2)],
                {"items": 5000, "shipping": 495, "discount": 0, "total": 5495},
            ),
        ]
        for cart, expected in cases:
            with self.subTest(cart=cart):
                self.assertEqual(checkout(cart), expected)


if __name__ == "__main__":
    unittest.main()
