"""Tests for order line-item math."""

from shop.orders import line_items_total, line_breakdown


def test_line_breakdown_single_item():
    items = [{'price': 5.0, 'quantity': 3}]
    assert line_breakdown(items) == [15.0]


def test_line_breakdown_multiple_items():
    items = [
        {'price': 2.0, 'quantity': 4},
        {'price': 10.0, 'quantity': 1},
        {'price': 3.5, 'quantity': 2},
    ]
    assert line_breakdown(items) == [8.0, 10.0, 7.0]


def test_line_breakdown_empty():
    assert line_breakdown([]) == []


def test_line_breakdown_sum_matches_line_items_total():
    items = [
        {'price': 6.0, 'quantity': 2},
        {'price': 4.0, 'quantity': 5},
    ]
    assert sum(line_breakdown(items)) == line_items_total(items)


def test_line_breakdown_returns_list():
    items = [{'price': 1.0, 'quantity': 1}]
    result = line_breakdown(items)
    assert isinstance(result, list)


def test_line_breakdown_length_matches_items():
    items = [
        {'price': 1.0, 'quantity': 1},
        {'price': 2.0, 'quantity': 2},
        {'price': 3.0, 'quantity': 3},
    ]
    assert len(line_breakdown(items)) == len(items)
