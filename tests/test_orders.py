"""Tests for orders.py."""
from shop.orders import most_expensive_item


def test_most_expensive_item_single():
    items = [{'name': 'apple', 'price': 1.0, 'quantity': 1}]
    assert most_expensive_item(items) == {'name': 'apple', 'price': 1.0, 'quantity': 1}


def test_most_expensive_item_multiple():
    items = [
        {'name': 'apple', 'price': 1.0, 'quantity': 2},
        {'name': 'gold', 'price': 999.99, 'quantity': 1},
        {'name': 'banana', 'price': 0.5, 'quantity': 5},
    ]
    result = most_expensive_item(items)
    assert result['name'] == 'gold'
    assert result['price'] == 999.99


def test_most_expensive_item_returns_dict():
    items = [
        {'name': 'cheap', 'price': 5.0, 'quantity': 10},
        {'name': 'expensive', 'price': 50.0, 'quantity': 1},
    ]
    result = most_expensive_item(items)
    assert isinstance(result, dict)
    assert result['price'] == 50.0


def test_most_expensive_item_tied_prices():
    items = [
        {'name': 'item_a', 'price': 10.0, 'quantity': 1},
        {'name': 'item_b', 'price': 10.0, 'quantity': 2},
    ]
    result = most_expensive_item(items)
    assert result['price'] == 10.0
