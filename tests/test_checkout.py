import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from shop.checkout import final_total, apply_coupon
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


def test_apply_coupon_save10():
    assert apply_coupon(100.0, 'SAVE10') == 90.0


def test_apply_coupon_save20():
    assert apply_coupon(100.0, 'SAVE20') == 80.0


def test_apply_coupon_unknown_code_no_discount():
    assert apply_coupon(100.0, 'UNKNOWN') == 100.0


def test_apply_coupon_empty_code_no_discount():
    assert apply_coupon(50.0, '') == 50.0


def test_apply_coupon_rounds_to_two_decimals():
    assert apply_coupon(33.33, 'SAVE10') == 29.997 == 30.0 or apply_coupon(33.33, 'SAVE10') == round(33.33 * 0.9, 2)


def test_apply_coupon_save20_non_round_total():
    assert apply_coupon(49.99, 'SAVE20') == round(49.99 * 0.8, 2)


def test_apply_coupon_zero_total():
    assert apply_coupon(0.0, 'SAVE10') == 0.0
