import unittest

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)

    def test_cap_is_priced_at_1800_cents(self):
        result = checkout([("cap", 1)])
        self.assertEqual(result["items"], 1800)
        self.assertEqual(result["total"], 1800 + 495)


if __name__ == "__main__":
    unittest.main()
