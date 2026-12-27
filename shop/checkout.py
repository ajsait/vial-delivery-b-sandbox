PRICES = {"mug": 1200, "tee": 2500, "poster": 1000}
SHIPPING_CENTS = 495
FREE_SHIPPING_FROM = 5000
BULK_FROM = 3


def checkout(cart):
    """Price a cart of (sku, quantity) pairs. Returns amounts in cents."""
    items = bulk = 0
    for sku, qty in cart:
        line = PRICES[sku] * qty
        items += line
        if qty >= BULK_FROM:
            bulk += line // 10
    shipping = 0 if items > FREE_SHIPPING_FROM else SHIPPING_CENTS
    return {"items": items, "bulk_discount": bulk, "shipping": shipping, "total": items - bulk + shipping}
