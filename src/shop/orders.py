"""Order line-item math."""


def line_items_total(items):
    """Sum price * quantity for each line item in the order."""
    for item in items:
        if item['price'] < 0:
            raise ValueError(f"Item price cannot be negative: {item['price']}")
        if item['quantity'] < 0:
            raise ValueError(f"Item quantity cannot be negative: {item['quantity']}")
    return sum(item['price'] * item['quantity'] for item in items)
