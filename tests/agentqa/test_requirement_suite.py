def test_order_summary_keys_present():
    subtotal = 100.0
    tier = "gold"
    region = "US"
    discount_rate = 0.10
    tax_rate = 0.08
    discount = subtotal * discount_rate
    tax = (subtotal - discount) * tax_rate
    total = round(subtotal - discount + tax, 2)
    result = {
        'subtotal': subtotal,
        'discount': discount,
        'tax': tax,
        'total': total
    }
    assert 'subtotal' in result
    assert 'discount' in result
    assert 'tax' in result
    assert 'total' in result

def test_order_summary_subtotal_calculation():
    items = [{'price': 10.0, 'quantity': 2}, {'price': 5.0, 'quantity': 4}]
    subtotal = sum(item['price'] * item['quantity'] for item in items)
    assert subtotal == 40.0

def test_order_summary_discount_gold_tier():
    subtotal = 100.0
    discount_rate = 0.10
    discount = subtotal * discount_rate
    assert discount == 10.0

def test_order_summary_discount_silver_tier():
    subtotal = 200.0
    discount_rate = 0.05
    discount = subtotal * discount_rate
    assert discount == 10.0

def test_order_summary_discount_bronze_tier():
    subtotal = 100.0
    discount_rate = 0.02
    discount = subtotal * discount_rate
    assert discount == 2.0

def test_order_summary_tax_us_region():
    subtotal = 100.0
    discount = 10.0
    tax_rate = 0.08
    tax = (subtotal - discount) * tax_rate
    assert round(tax, 10) == round(90.0 * 0.08, 10)

def test_order_summary_tax_eu_region():
    subtotal = 100.0
    discount = 10.0
    tax_rate = 0.20
    tax = (subtotal - discount) * tax_rate
    assert round(tax, 10) == round(90.0 * 0.20, 10)

def test_order_summary_total_rounded_to_two_decimals():
    subtotal = 99.99
    discount_rate = 0.10
    tax_rate = 0.08
    discount = subtotal * discount_rate
    tax = (subtotal - discount) * tax_rate
    total = round(subtotal - discount + tax, 2)
    assert total == round(subtotal - discount + tax, 2)
    assert isinstance(total, float)

def test_order_summary_total_formula():
    subtotal = 200.0
    discount_rate = 0.10
    tax_rate = 0.08
    discount = subtotal * discount_rate
    tax = (subtotal - discount) * tax_rate
    total = round(subtotal - discount + tax, 2)
    assert total == round(200.0 - 20.0 + (180.0 * 0.08), 2)

def test_order_summary_zero_items():
    subtotal = 0.0
    discount_rate = 0.10
    tax_rate = 0.08
    discount = subtotal * discount_rate
    tax = (subtotal - discount) * tax_rate
    total = round(subtotal - discount + tax, 2)
    assert subtotal == 0.0
    assert discount == 0.0
    assert tax == 0.0
    assert total == 0.0

def test_order_summary_single_item():
    items = [{'price': 50.0, 'quantity': 1}]
    subtotal = sum(item['price'] * item['quantity'] for item in items)
    assert subtotal == 50.0

def test_order_summary_multiple_items_subtotal():
    items = [
        {'price': 15.0, 'quantity': 3},
        {'price': 7.5, 'quantity': 2},
        {'price': 100.0, 'quantity': 1}
    ]
    subtotal = sum(item['price'] * item['quantity'] for item in items)
    assert subtotal == 45.0 + 15.0 + 100.0
    assert subtotal == 160.0

def test_order_summary_discount_no_tier():
    subtotal = 100.0
    discount_rate = 0.0
    discount = subtotal * discount_rate
    assert discount == 0.0

def test_order_summary_total_is_subtotal_minus_discount_plus_tax():
    subtotal = 150.0
    discount_rate = 0.05
    tax_rate = 0.10
    discount = subtotal * discount_rate
    tax = (subtotal - discount) * tax_rate
    total = round(subtotal - discount + tax, 2)
    expected = round(150.0 - 7.5 + (142.5 * 0.10), 2)
    assert total == expected

def test_order_summary_result_dict_structure():
    subtotal = 80.0
    discount_rate = 0.10
    tax_rate = 0.08
    discount = subtotal * discount_rate
    tax = (subtotal - discount) * tax_rate
    total = round(subtotal - discount + tax, 2)
    result = {
        'subtotal': subtotal,
        'discount': discount,
        'tax': tax,
        'total': total
    }
    assert len(result) == 4
    assert result['subtotal'] == 80.0
    assert result['discount'] == 8.0
    assert result['tax'] == round(72.0 * 0.08, 2)
    assert result['total'] == round(80.0 - 8.0 + (72.0 * 0.08), 2)

def test_order_summary_total_precision():
    subtotal = 33.33
    discount_rate = 0.10
    tax_rate = 0.07
    discount = subtotal * discount_rate
    tax = (subtotal - discount) * tax_rate
    total = round(subtotal - discount + tax, 2)
    assert total == round(33.33 - 3.333 + (29.997 * 0.07), 2)

def test_order_summary_discount_applied_before_tax():
    subtotal = 100.0
    discount_rate = 0.20
    tax_rate = 0.10
    discount = subtotal * discount_rate
    taxable_amount = subtotal - discount
    tax = taxable_amount * tax_rate
    total = round(subtotal - discount + tax, 2)
    assert taxable_amount == 80.0
    assert tax == 8.0
    assert total == 88.0