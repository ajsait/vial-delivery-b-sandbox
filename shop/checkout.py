PRICES = {"mug": 1200, "tee": 2500, "poster": 1000}
SHIPPING_CENTS = 495
FREE_SHIPPING_FROM = 5000
BUNDLE_SKUS = ("mug", "tee")
BUNDLE_DISCOUNT_CENTS = 300


def checkout(cart):
    """Price a cart of (sku, quantity) pairs. Returns amounts in cents."""
    cart = list(cart)  # read twice below; accept one-pass iterables
    items = sum(PRICES[sku] * qty for sku, qty in cart)
    shipping = 0 if items > FREE_SHIPPING_FROM else SHIPPING_CENTS
    discount = BUNDLE_DISCOUNT_CENTS if _has_bundle(cart) else 0
    return {
        "items": items,
        "shipping": shipping,
        "discount": discount,
        "total": items + shipping - discount,
    }


def _has_bundle(cart):
    """True when the cart holds at least one of every bundle SKU."""
    quantities = {}
    for sku, qty in cart:
        quantities[sku] = quantities.get(sku, 0) + qty
    return all(quantities.get(sku, 0) >= 1 for sku in BUNDLE_SKUS)
