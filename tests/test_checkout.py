import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from shop.checkout import final_total, order_summary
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


def test_order_summary_keys_present():
    items = [{'price': 10.0, 'quantity': 1}]
    result = order_summary(items, 'standard', 'us')
    assert set(result.keys()) == {'subtotal', 'discount', 'tax', 'total'}


def test_order_summary_standard_tier_no_discount():
    # standard tier has 0% discount
    items = [{'price': 100.0, 'quantity': 1}]
    result = order_summary(items, 'standard', 'us')
    assert result['subtotal'] == 100.0
    assert result['discount'] == 0.0
    assert result['tax'] == 100.0 * 0.07
    assert result['total'] == round(100.0 + 100.0 * 0.07, 2)


def test_order_summary_gold_tier_eu_region():
    # gold = 10% discount, eu = 20% tax
    items = [{'price': 200.0, 'quantity': 1}]
    result = order_summary(items, 'gold', 'eu')
    subtotal = 200.0
    discount = 200.0 * 0.10
    tax = (subtotal - discount) * 0.20
    total = round(subtotal - discount + tax, 2)
    assert result['subtotal'] == subtotal
    assert result['discount'] == discount
    assert result['tax'] == tax
    assert result['total'] == total


def test_order_summary_silver_tier_ca_region():
    # silver = 5% discount, ca = 5% tax
    items = [{'price': 50.0, 'quantity': 2}, {'price': 10.0, 'quantity': 3}]
    result = order_summary(items, 'silver', 'ca')
    subtotal = 50.0 * 2 + 10.0 * 3  # 130.0
    discount = subtotal * 0.05
    tax = (subtotal - discount) * 0.05
    total = round(subtotal - discount + tax, 2)
    assert result['subtotal'] == subtotal
    assert result['discount'] == discount
    assert result['tax'] == tax
    assert result['total'] == total


def test_order_summary_unknown_tier_and_region():
    # unknown tier and region default to 0% discount and 0% tax
    items = [{'price': 40.0, 'quantity': 1}]
    result = order_summary(items, 'mystery', 'mars')
    assert result['subtotal'] == 40.0
    assert result['discount'] == 0.0
    assert result['tax'] == 0.0
    assert result['total'] == 40.0


def test_order_summary_total_is_rounded_to_two_decimals():
    # Use values that produce a repeating decimal to verify rounding
    items = [{'price': 1.0, 'quantity': 3}]  # subtotal = 3.0
    result = order_summary(items, 'silver', 'eu')
    # discount = 3.0 * 0.05 = 0.15, tax = 2.85 * 0.20 = 0.57, total = 3.42
    assert result['total'] == round(result['subtotal'] - result['discount'] + result['tax'], 2)
    assert isinstance(result['total'], float)
