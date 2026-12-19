import unittest

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)

    def test_cart_at_threshold_ships_free(self):
        # 2 tees = 5000 cents, exactly the free-shipping threshold.
        self.assertEqual(checkout([("tee", 2)]), {"items": 5000, "shipping": 0, "total": 5000})

    def test_cart_below_threshold_pays_shipping(self):
        # 3 mugs + 1 poster = 4600 cents, below the threshold.
        self.assertEqual(checkout([("mug", 3), ("poster", 1)])["shipping"], 495)


if __name__ == "__main__":
    unittest.main()
