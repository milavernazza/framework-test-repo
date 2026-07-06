"""Order line-item math."""


def line_items_total(items):
    """Sum price * quantity for each line item in the order."""
    return sum(item['price'] * item['quantity'] for item in items)


def average_item_price(items):
    """Return the mean of each item's 'price', or 0.0 for an empty list."""
    if not items:
        return 0.0
    return sum(item['price'] for item in items) / len(items)
