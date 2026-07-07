import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from shop.checkout import final_total, free_shipping
from shop.orders import line_items_total
from shop.pricing import discount_rate, tax_rate


def test_line_items_total_sums_order():
    items = [{'price': 10.0, 'quantity': 2}, {'price': 5.5, 'quantity': 1}]
    assert line_items_total(items) == 25.5


def test_pricing_rates_known_values():
    assert discount_rate('gold') == 0.10
    assert tax_rate('eu') == 0.20


def test_pricing_rates_default_to_zero():
    assert discount_rate('mystery') == 0.0
    assert tax_rate('mars') == 0.0


def test_final_total_returns_subtotal_today():
    # Baseline behaviour before the discount/tax ticket is applied.
    items = [{'price': 10.0, 'quantity': 2}, {'price': 5.5, 'quantity': 1}]
    assert final_total(items, 'standard', 'us') == 25.5


def test_free_shipping_over_threshold():
    # Subtotal = 60.0, which is > 50, so free shipping applies.
    items = [{'price': 30.0, 'quantity': 2}]
    assert free_shipping(items) is True


def test_free_shipping_exactly_at_threshold():
    # Subtotal = 50.0, which is NOT > 50, so free shipping does not apply.
    items = [{'price': 25.0, 'quantity': 2}]
    assert free_shipping(items) is False


def test_free_shipping_below_threshold():
    # Subtotal = 25.5, which is < 50, so free shipping does not apply.
    items = [{'price': 10.0, 'quantity': 2}, {'price': 5.5, 'quantity': 1}]
    assert free_shipping(items) is False
