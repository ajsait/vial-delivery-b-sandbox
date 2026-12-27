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
    def test_bulk_discount(self):
        self.assertEqual(checkout([("mug", 4)])["bulk_discount"], 480)

    def test_bulk_discount_starts_at_three(self):
        order = checkout([("mug", 3)])
        self.assertEqual(order["bulk_discount"], 360)
        self.assertEqual(order["total"], 3735)

    def test_no_bulk_discount_below_three(self):
        self.assertEqual(checkout([("mug", 2)])["bulk_discount"], 0)

    def test_bulk_discount_for_iterator_cart(self):
        self.assertEqual(checkout(iter([("mug", 3)]))["total"], 3735)
