import unittest

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)


if __name__ == "__main__":
    unittest.main()


class BulkTest(unittest.TestCase):
    def test_two_mugs_do_not_receive_bulk_discount(self):
        self.assertEqual(checkout([("mug", 2)])["bulk_discount"], 0)

    def test_three_mugs_receive_bulk_discount(self):
        self.assertEqual(
            checkout([("mug", 3)]),
            {"items": 3600, "bulk_discount": 360, "shipping": 495, "total": 3735},
        )

    def test_bulk_discount(self):
        self.assertEqual(checkout([("mug", 4)])["bulk_discount"], 480)
