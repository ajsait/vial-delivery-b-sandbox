import unittest

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)

    def test_cart_of_exactly_threshold_ships_free(self):
        # tee x2 = 5000 cents: free shipping starts *from* 5000, inclusive.
        result = checkout([("tee", 2)])
        self.assertEqual(result["shipping"], 0)
        self.assertEqual(result["total"], 5000)

    def test_cart_just_below_threshold_pays_shipping(self):
        result = checkout([("tee", 1), ("mug", 2)])  # 4900
        self.assertEqual(result["shipping"], 495)


if __name__ == "__main__":
    unittest.main()
