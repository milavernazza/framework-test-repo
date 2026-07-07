"""Order line-item math."""


def line_items_total(items):
    """Sum price * quantity for each line item in the order."""
    for item in items:
        quantity = item['quantity']
        if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity <= 0:
            raise ValueError(f"Quantity must be a positive integer, got {quantity!r}")
    return sum(item['price'] * item['quantity'] for item in items)
