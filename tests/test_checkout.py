import unittest

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)

    def test_cart_of_exactly_threshold_ships_free(self):
        # 2 tees = 5000 cents, exactly the free-shipping threshold.
        result = checkout([("tee", 2)])
        self.assertEqual(result["items"], 5000)
        self.assertEqual(result["shipping"], 0)
        self.assertEqual(result["total"], 5000)

    def test_cart_just_below_threshold_pays_shipping(self):
        # 3 mugs + 1 poster = 4600 cents, below the threshold.
        result = checkout([("mug", 3), ("poster", 1)])
        self.assertEqual(result["items"], 4600)
        self.assertEqual(result["shipping"], 495)


if __name__ == "__main__":
    unittest.main()
