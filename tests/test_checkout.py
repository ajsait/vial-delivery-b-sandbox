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
        result = checkout([("mug", 3)])
        self.assertEqual(result["bulk_discount"], 360)
        self.assertEqual(result["total"], 3735)

    def test_no_bulk_discount_below_three(self):
        self.assertEqual(checkout([("mug", 2)])["bulk_discount"], 0)

    def test_bulk_discount_when_cart_is_an_iterator(self):
        self.assertEqual(checkout(iter([("mug", 3)])), checkout([("mug", 3)]))

    def test_bulk_discount_counts_an_item_across_lines(self):
        split = checkout([("mug", 1), ("tee", 1), ("mug", 2)])
        self.assertEqual(split["bulk_discount"], 360)
        self.assertEqual(checkout([("mug", 3), ("mug", 1)]), checkout([("mug", 4)]))

    def test_different_items_do_not_combine_for_bulk_discount(self):
        self.assertEqual(checkout([("mug", 2), ("poster", 2)])["bulk_discount"], 0)
