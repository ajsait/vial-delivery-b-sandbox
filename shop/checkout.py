PRICES = {"mug": 1200, "tee": 2500, "poster": 1000}
SHIPPING_CENTS = 495
FREE_SHIPPING_FROM = 5000
BUNDLE_SKUS = ("mug", "tee")
BUNDLE_DISCOUNT_CENTS = 300


def checkout(cart):
    """Price a cart of (sku, quantity) pairs. Returns amounts in cents."""
    items = 0
    in_cart = set()
    for sku, qty in cart:  # single pass: the cart may be a one-shot iterable
        items += PRICES[sku] * qty
        if qty >= 1:
            in_cart.add(sku)
    shipping = 0 if items > FREE_SHIPPING_FROM else SHIPPING_CENTS
    bundle = all(sku in in_cart for sku in BUNDLE_SKUS)
    discount = BUNDLE_DISCOUNT_CENTS if bundle else 0
    return {
        "items": items,
        "shipping": shipping,
        "discount": discount,
        "total": items + shipping - discount,
    }
