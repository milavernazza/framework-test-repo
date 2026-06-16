"""Checkout total calculation."""


def calculate_total(items):
    """Sum price * quantity for each line item at checkout."""
    return sum(item['price'] * item['quantity'] for item in items)
