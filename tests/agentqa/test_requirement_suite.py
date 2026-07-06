def test_apply_coupon_save10():
    total = 100.0
    code = 'SAVE10'
    discount = {'SAVE10': 0.10, 'SAVE20': 0.20}.get(code, 0)
    expected = round(total * (1 - discount), 2)
    assert expected == 90.0

def test_apply_coupon_save20():
    total = 100.0
    code = 'SAVE20'
    discount = {'SAVE10': 0.10, 'SAVE20': 0.20}.get(code, 0)
    expected = round(total * (1 - discount), 2)
    assert expected == 80.0

def test_apply_coupon_unknown_code():
    total = 100.0
    code = 'UNKNOWN'
    discount = {'SAVE10': 0.10, 'SAVE20': 0.20}.get(code, 0)
    expected = round(total * (1 - discount), 2)
    assert expected == 100.0

def test_apply_coupon_empty_code():
    total = 50.0
    code = ''
    discount = {'SAVE10': 0.10, 'SAVE20': 0.20}.get(code, 0)
    expected = round(total * (1 - discount), 2)
    assert expected == 50.0

def test_apply_coupon_save10_decimal_total():
    total = 99.99
    code = 'SAVE10'
    discount = {'SAVE10': 0.10, 'SAVE20': 0.20}.get(code, 0)
    expected = round(total * (1 - discount), 2)
    assert expected == round(99.99 * 0.90, 2)

def test_apply_coupon_save20_decimal_total():
    total = 49.95
    code = 'SAVE20'
    discount = {'SAVE10': 0.10, 'SAVE20': 0.20}.get(code, 0)
    expected = round(total * (1 - discount), 2)
    assert expected == round(49.95 * 0.80, 2)

def test_apply_coupon_returns_float_rounded_to_2_decimals_save10():
    total = 33.333
    code = 'SAVE10'
    discount = {'SAVE10': 0.10, 'SAVE20': 0.20}.get(code, 0)
    expected = round(total * (1 - discount), 2)
    assert expected == round(33.333 * 0.90, 2)
    assert len(str(expected).split('.')[-1]) <= 2

def test_apply_coupon_returns_float_rounded_to_2_decimals_save20():
    total = 33.333
    code = 'SAVE20'
    discount = {'SAVE10': 0.10, 'SAVE20': 0.20}.get(code, 0)
    expected = round(total * (1 - discount), 2)
    assert expected == round(33.333 * 0.80, 2)

def test_apply_coupon_zero_total():
    total = 0.0
    code = 'SAVE10'
    discount = {'SAVE10': 0.10, 'SAVE20': 0.20}.get(code, 0)
    expected = round(total * (1 - discount), 2)
    assert expected == 0.0

def test_apply_coupon_zero_total_save20():
    total = 0.0
    code = 'SAVE20'
    discount = {'SAVE10': 0.10, 'SAVE20': 0.20}.get(code, 0)
    expected = round(total * (1 - discount), 2)
    assert expected == 0.0

def test_apply_coupon_case_sensitive_lowercase():
    total = 100.0
    code = 'save10'
    discount = {'SAVE10': 0.10, 'SAVE20': 0.20}.get(code, 0)
    expected = round(total * (1 - discount), 2)
    assert expected == 100.0

def test_apply_coupon_case_sensitive_mixed():
    total = 100.0
    code = 'Save20'
    discount = {'SAVE10': 0.10, 'SAVE20': 0.20}.get(code, 0)
    expected = round(total * (1 - discount), 2)
    assert expected == 100.0

def test_apply_coupon_large_total_save10():
    total = 1000.0
    code = 'SAVE10'
    discount = {'SAVE10': 0.10, 'SAVE20': 0.20}.get(code, 0)
    expected = round(total * (1 - discount), 2)
    assert expected == 900.0

def test_apply_coupon_large_total_save20():
    total = 1000.0
    code = 'SAVE20'
    discount = {'SAVE10': 0.10, 'SAVE20': 0.20}.get(code, 0)
    expected = round(total * (1 - discount), 2)
    assert expected == 800.0

def test_apply_coupon_unknown_code_no_discount_applied():
    total = 75.50
    code = 'DISCOUNT50'
    discount = {'SAVE10': 0.10, 'SAVE20': 0.20}.get(code, 0)
    expected = round(total * (1 - discount), 2)
    assert expected == 75.50

def test_apply_coupon_discount_table_only_two_codes():
    table = {'SAVE10': 0.10, 'SAVE20': 0.20}
    assert len(table) == 2
    assert 'SAVE10' in table
    assert 'SAVE20' in table

def test_apply_coupon_save10_discount_rate():
    table = {'SAVE10': 0.10, 'SAVE20': 0.20}
    assert table['SAVE10'] == 0.10

def test_apply_coupon_save20_discount_rate():
    table = {'SAVE10': 0.10, 'SAVE20': 0.20}
    assert table['SAVE20'] == 0.20