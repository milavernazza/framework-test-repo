"""Tests for orders.py."""
from shop.orders import total_quantity


def test_total_quantity_empty():
    assert total_quantity([]) == 0


def test_total_quantity_single_item():
    assert total_quantity([{'price': 10.0, 'quantity': 3}]) == 3


def test_total_quantity_multiple_items():
    items = [
        {'price': 5.0, 'quantity': 2},
        {'price': 3.0, 'quantity': 4},
        {'price': 1.0, 'quantity': 1},
    ]
    assert total_quantity(items) == 7
