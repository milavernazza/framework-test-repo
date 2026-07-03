"""Order line-item math."""


def line_items_total(items):
    """Sum price * quantity for each line item in the order."""
    return sum(item['price'] * item['quantity'] for item in items)


def order_item_count(items):
    """Return the number of line items in the order."""
    return len(items)
