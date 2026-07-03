import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from shop.checkout import final_total, discounted_price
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


def test_discounted_price_gold_tier():
    # gold tier has 10% discount
    assert discounted_price(100.0, 'gold') == 90.0


def test_discounted_price_silver_tier():
    # silver tier has 5% discount
    assert discounted_price(200.0, 'silver') == 190.0


def test_discounted_price_standard_tier():
    # standard tier has 0% discount
    assert discounted_price(50.0, 'standard') == 50.0


def test_discounted_price_unknown_tier():
    # unknown tier defaults to 0% discount
    assert discounted_price(75.0, 'unknown') == 75.0


def test_discounted_price_rounds_to_two_decimals():
    # 10.00 * (1 - 0.05) = 9.50, but test with a value that exercises rounding
    assert discounted_price(10.99, 'silver') == round(10.99 * 0.95, 2)
