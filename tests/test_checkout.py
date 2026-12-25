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
        for name, amount in r.items():
            self.assertIs(type(amount), int, name)

    def test_non_member_result_is_unchanged(self):
        expected = {"items": 1200, "shipping": 495, "total": 1695}
        self.assertEqual(checkout([("mug", 1)]), expected)
        self.assertEqual(checkout([("mug", 1)], member=False), expected)


if __name__ == "__main__":
    unittest.main()
