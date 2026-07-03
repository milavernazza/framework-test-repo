"""Order line-item math."""


def line_items_total(items):
    """Sum price * quantity for each line item in the order."""
    return sum(item['price'] * item['quantity'] for item in items)


def total_quantity(items):
    """Return the sum of quantities for each line item in the order."""
    return sum(item['quantity'] for item in items)
