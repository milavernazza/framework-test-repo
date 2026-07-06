"""Tests for orders.py."""
from shop.orders import average_item_price


def test_average_item_price_empty():
    assert average_item_price([]) == 0.0


def test_average_item_price_single():
    assert average_item_price([{'price': 10.0}]) == 10.0


def test_average_item_price_multiple():
    items = [{'price': 10.0}, {'price': 20.0}, {'price': 30.0}]
    assert average_item_price(items) == 20.0


def test_average_item_price_mixed():
    items = [{'price': 5.0}, {'price': 15.0}]
    assert average_item_price(items) == 10.0
