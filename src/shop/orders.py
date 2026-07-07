"""Order line-item math."""


def line_items_total(items):
    """Sum price * quantity for each line item in the order."""
    return sum(item['price'] * item['quantity'] for item in items)


def format_line(name, qty, total):
    """Return a formatted line string for an order item."""
    return f"{name} x {qty} = {total}"
