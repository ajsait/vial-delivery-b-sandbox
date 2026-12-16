PRICES = {"mug": 1200, "tee": 2500, "poster": 1000}
SHIPPING_CENTS = 495
FREE_SHIPPING_FROM = 5000


def checkout(cart, member=False):
    """Price a cart of (sku, quantity) pairs. Returns amounts in cents."""
    items = sum(PRICES[sku] * qty for sku, qty in cart)
    shipping = 0 if items > FREE_SHIPPING_FROM else SHIPPING_CENTS
    # Members get 10% off products only (never shipping), in whole cents, rounded down.
    discount = items // 10 if member else 0
    return {"items": items, "shipping": shipping, "discount": discount, "total": items + shipping - discount}
