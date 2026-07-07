import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from shop.checkout import final_total
from shop.orders import line_items_total
from shop.pricing import discount_rate, tax_rate, subtotal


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


def test_subtotal_sums_price_times_qty():
    items = [{'price': 10.0, 'qty': 2}, {'price': 5.5, 'qty': 4}]
    assert subtotal(items) == 10.0 * 2 + 5.5 * 4


def test_subtotal_empty_items():
    assert subtotal([]) == 0


def test_subtotal_single_item():
    items = [{'price': 7.25, 'qty': 3}]
    assert subtotal(items) == 21.75
