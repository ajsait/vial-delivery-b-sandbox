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

    def test_amounts_are_integer_cents(self):
        for cart in ([("mug", 1)], [("tee", 3)], [("poster", 2), ("mug", 1)]):
            for member in (False, True):
                r = checkout(cart, member=member)
                for key, value in r.items():
                    self.assertIs(type(value), int, (cart, member, key))

    def test_non_member_pays_full_price(self):
        r = checkout([("mug", 1)])
        self.assertEqual(r["discount"], 0)
        self.assertEqual(r["total"], 1695)


if __name__ == "__main__":
    unittest.main()
