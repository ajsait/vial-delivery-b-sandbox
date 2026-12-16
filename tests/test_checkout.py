import unittest

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        cart = [("mug", 1)]
        expected = {"items": 1200, "shipping": 495, "total": 1695}
        self.assertEqual(checkout(cart), expected)
        self.assertEqual(checkout(cart, member=False), expected)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)


class MemberTest(unittest.TestCase):
    def test_member_discount_excludes_shipping(self):
        r = checkout([("mug", 1)], member=True)
        self.assertIs(type(r["discount"]), int)
        self.assertIs(type(r["total"]), int)
        self.assertEqual(r["discount"], 120)
        self.assertEqual(r["total"], 1575)


if __name__ == "__main__":
    unittest.main()
