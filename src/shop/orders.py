"""Order line-item math."""


def line_items_total(items):
    """Sum price * quantity for each line item in the order."""
    return sum(item['price'] * item['quantity'] for item in items)


def most_expensive_item(items):
    """Return the item dict with the highest 'price'."""
    return max(items, key=lambda item: item['price'])
