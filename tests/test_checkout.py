import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from shop.checkout import final_total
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


def test_line_items_total_raises_on_negative_price():
    items = [{'price': -5.0, 'quantity': 2}]
    with pytest.raises(ValueError):
        line_items_total(items)


def test_line_items_total_raises_on_negative_quantity():
    items = [{'price': 10.0, 'quantity': -1}]
    with pytest.raises(ValueError):
        line_items_total(items)


def test_line_items_total_raises_on_negative_price_in_mixed_list():
    items = [{'price': 10.0, 'quantity': 2}, {'price': -1.0, 'quantity': 3}]
    with pytest.raises(ValueError):
        line_items_total(items)


def test_line_items_total_raises_on_negative_quantity_in_mixed_list():
    items = [{'price': 10.0, 'quantity': 2}, {'price': 5.0, 'quantity': -3}]
    with pytest.raises(ValueError):
        line_items_total(items)
