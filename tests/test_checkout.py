import unittest

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)


class MemberTest(unittest.TestCase):
    def test_member_discount_excludes_shipping(self):
        r = checkout([("mug", 1)], member=True)
        self.assertEqual(r["discount"], 120)
        self.assertEqual(r["total"], 1575)

    def test_member_amounts_are_integer_cents(self):
        r = checkout([("mug", 1)], member=True)
        self.assertIs(type(r["discount"]), int)
        self.assertIs(type(r["total"]), int)

    def test_member_discount_with_free_shipping(self):
        r = checkout([("tee", 3)], member=True)
        self.assertEqual((r["items"], r["shipping"], r["discount"], r["total"]), (7500, 0, 750, 6750))

    def test_free_shipping_uses_pre_discount_items(self):
        r = checkout([("mug", 1), ("poster", 4)], member=True)
        self.assertEqual((r["items"], r["shipping"], r["discount"], r["total"]), (5200, 0, 520, 4680))

    def test_non_member_result_unchanged(self):
        self.assertEqual(checkout([("mug", 1)]), {"items": 1200, "shipping": 495, "total": 1695})


if __name__ == "__main__":
    unittest.main()
