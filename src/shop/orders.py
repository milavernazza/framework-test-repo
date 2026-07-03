"""Order line-item math."""


def line_items_total(items):
    """Sum price * quantity for each line item in the order."""
    return sum(item['price'] * item['quantity'] for item in items)


def line_breakdown(items):
    """Return a list of each item's price * quantity line total."""
    return [item['price'] * item['quantity'] for item in items]
