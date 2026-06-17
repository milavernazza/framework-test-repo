"""Checkout total composition.

Composes the order subtotal with the customer's tier discount and the
region tax. Today it only returns the raw subtotal — discount and tax are
not yet applied.
"""

from shop.orders import line_items_total


def final_total(items, tier, region):
    """Final amount the customer pays for an order.

    Currently returns the bare subtotal; the tier discount and region tax
    are not yet wired in.
    """
    return line_items_total(items)
