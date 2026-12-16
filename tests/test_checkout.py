import unittest

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        expected = {"items": 1200, "shipping": 495, "total": 1695}
        self.assertEqual(checkout([("mug", 1)]), expected)
        self.assertEqual(checkout([("mug", 1)], member=False), expected)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)


class MemberTest(unittest.TestCase):
    def test_member_discount_excludes_shipping(self):
        r = checkout([("mug", 1)], member=True)
        self.assertIs(type(r["discount"]), int)
        self.assertIs(type(r["total"]), int)
        self.assertEqual(r["discount"], 120)
        self.assertEqual(r["total"], 1575)


    def test_member_discount_does_not_change_shipping_eligibility(self):
        at_threshold = checkout([("tee", 2)], member=True)
        above_threshold = checkout([("mug", 1), ("poster", 4)], member=True)
        self.assertEqual(at_threshold["shipping"], 495)
        self.assertEqual(above_threshold["shipping"], 0)

    def test_empty_member_cart(self):
        r = checkout([], member=True)
        self.assertEqual(r, {"items": 0, "shipping": 495, "discount": 0, "total": 495})
        self.assertIs(type(r["discount"]), int)
        self.assertIs(type(r["total"]), int)


if __name__ == "__main__":
    unittest.main()
