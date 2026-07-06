"""Order line-item math."""


def line_items_total(items):
    """Sum price * quantity for each line item in the order."""
    for item in items:
        if item['price'] < 0:
            raise ValueError(f"Item has negative price: {item['price']}")
        if item['quantity'] < 0:
            raise ValueError(f"Item has negative quantity: {item['quantity']}")
    return sum(item['price'] * item['quantity'] for item in items)
