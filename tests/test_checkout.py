import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from shop.checkout import final_total
from shop.orders import line_items_total
from shop.pricing import discount_rate, tax_rate, percent_discount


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


def test_percent_discount_zero_percent():
    assert percent_discount(100.0, 0) == 100.0


def test_percent_discount_ten_percent():
    assert percent_discount(200.0, 10) == 180.0


def test_percent_discount_hundred_percent():
    assert percent_discount(50.0, 100) == 0.0


def test_percent_discount_fractional_percent():
    assert percent_discount(100.0, 5) == 95.0
