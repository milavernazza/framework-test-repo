"""Checkout total composition.

Composes the order subtotal with the customer's tier discount and the
region tax. Today it only returns the raw subtotal — discount and tax are
not yet applied.
"""

from shop.orders import line_items_total
from shop.pricing import discount_rate, tax_rate


def final_total(items, tier, region):
    """Final amount the customer pays for an order.

    Currently returns the bare subtotal; the tier discount and region tax
    are not yet wired in.
    """
    return line_items_total(items)


def order_summary(items, tier, region):
    """Return a dict summarising the order with subtotal, discount, tax, and total.

    subtotal = line_items_total(items)
    discount = subtotal * discount_rate(tier)
    tax      = (subtotal - discount) * tax_rate(region)
    total    = round(subtotal - discount + tax, 2)
    """
    subtotal = line_items_total(items)
    discount = subtotal * discount_rate(tier)
    tax = (subtotal - discount) * tax_rate(region)
    total = round(subtotal - discount + tax, 2)
    return {
        'subtotal': subtotal,
        'discount': discount,
        'tax': tax,
        'total': total,
    }
