"""Checkout total composition.

Composes the order subtotal with the customer's tier discount and the
region tax. Today it only returns the raw subtotal — discount and tax are
not yet applied.
"""

from shop.orders import line_items_total

_COUPONS = {'SAVE10': 0.10, 'SAVE20': 0.20}


def final_total(items, tier, region):
    """Final amount the customer pays for an order.

    Currently returns the bare subtotal; the tier discount and region tax
    are not yet wired in.
    """
    return line_items_total(items)


def apply_coupon(total, code):
    """Apply a coupon code to a total and return the discounted total.

    Known codes: 'SAVE10' (10% off), 'SAVE20' (20% off).
    Unknown codes apply no discount.
    Returns the discounted total rounded to 2 decimal places.
    """
    discount = _COUPONS.get(code, 0.0)
    return round(total * (1 - discount), 2)
