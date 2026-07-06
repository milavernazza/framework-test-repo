"""Tests for order_item_count."""

from shop.orders import order_item_count


def test_empty_order_returns_zero():
    assert order_item_count([]) == 0


def test_single_item_returns_one():
    items = [{'price': 10.0, 'quantity': 2}]
    assert order_item_count(items) == 1


def test_multiple_items_returns_correct_count():
    items = [
        {'price': 5.0, 'quantity': 1},
        {'price': 15.0, 'quantity': 3},
        {'price': 7.5, 'quantity': 2},
    ]
    assert order_item_count(items) == 3


def test_count_is_number_of_lines_not_quantities():
    items = [
        {'price': 1.0, 'quantity': 100},
        {'price': 2.0, 'quantity': 200},
    ]
    assert order_item_count(items) == 2
