"""Tests for the bulk_discount function in shop.pricing."""

from shop.pricing import bulk_discount


def test_bulk_discount_returns_five_percent_at_exactly_ten():
    assert bulk_discount(10) == 0.05


def test_bulk_discount_returns_five_percent_above_ten():
    assert bulk_discount(100) == 0.05


def test_bulk_discount_returns_zero_below_ten():
    assert bulk_discount(9) == 0.0


def test_bulk_discount_returns_zero_for_one():
    assert bulk_discount(1) == 0.0


def test_bulk_discount_returns_zero_for_zero():
    assert bulk_discount(0) == 0.0
