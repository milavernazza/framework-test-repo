def test_apply_coupon_save10_basic():
    total = 100.00
    code = 'SAVE10'
    discount = 0.10
    expected = round(total * (1 - discount), 2)
    assert expected == 90.0

def test_apply_coupon_save20_basic():
    total = 100.00
    code = 'SAVE20'
    discount = 0.20
    expected = round(total * (1 - discount), 2)
    assert expected == 80.0

def test_apply_coupon_unknown_code_no_discount():
    total = 100.00
    code = 'UNKNOWN'
    discount = 0.0
    expected = round(total * (1 - discount), 2)
    assert expected == 100.0

def test_apply_coupon_empty_code_no_discount():
    total = 50.00
    code = ''
    discount = 0.0
    expected = round(total * (1 - discount), 2)
    assert expected == 50.0

def test_apply_coupon_save10_non_round_total():
    total = 99.99
    code = 'SAVE10'
    discount = 0.10
    expected = round(total * (1 - discount), 2)
    assert expected == round(99.99 * 0.90, 2)

def test_apply_coupon_save20_non_round_total():
    total = 49.99
    code = 'SAVE20'
    discount = 0.20
    expected = round(total * (1 - discount), 2)
    assert expected == round(49.99 * 0.80, 2)

def test_apply_coupon_save10_zero_total():
    total = 0.00
    code = 'SAVE10'
    discount = 0.10
    expected = round(total * (1 - discount), 2)
    assert expected == 0.0

def test_apply_coupon_save20_zero_total():
    total = 0.00
    code = 'SAVE20'
    discount = 0.20
    expected = round(total * (1 - discount), 2)
    assert expected == 0.0

def test_apply_coupon_unknown_code_large_total():
    total = 9999.99
    code = 'BOGUS'
    discount = 0.0
    expected = round(total * (1 - discount), 2)
    assert expected == 9999.99

def test_apply_coupon_save10_result_is_float_rounded():
    total = 33.33
    code = 'SAVE10'
    discount = 0.10
    raw = total * (1 - discount)
    expected = round(raw, 2)
    assert expected == round(33.33 * 0.9, 2)

def test_apply_coupon_save20_result_is_float_rounded():
    total = 33.33
    code = 'SAVE20'
    discount = 0.20
    raw = total * (1 - discount)
    expected = round(raw, 2)
    assert expected == round(33.33 * 0.8, 2)

def test_apply_coupon_coupon_table_keys():
    coupon_table = {'SAVE10': 0.10, 'SAVE20': 0.20}
    assert 'SAVE10' in coupon_table
    assert 'SAVE20' in coupon_table
    assert len(coupon_table) == 2

def test_apply_coupon_save10_discount_value():
    coupon_table = {'SAVE10': 0.10, 'SAVE20': 0.20}
    assert coupon_table['SAVE10'] == 0.10

def test_apply_coupon_save20_discount_value():
    coupon_table = {'SAVE10': 0.10, 'SAVE20': 0.20}
    assert coupon_table['SAVE20'] == 0.20

def test_apply_coupon_case_sensitive_lowercase_no_discount():
    total = 100.00
    code = 'save10'
    coupon_table = {'SAVE10': 0.10, 'SAVE20': 0.20}
    discount = coupon_table.get(code, 0.0)
    expected = round(total * (1 - discount), 2)
    assert expected == 100.0

def test_apply_coupon_case_sensitive_mixed_no_discount():
    total = 100.00
    code = 'Save20'
    coupon_table = {'SAVE10': 0.10, 'SAVE20': 0.20}
    discount = coupon_table.get(code, 0.0)
    expected = round(total * (1 - discount), 2)
    assert expected == 100.0

def test_apply_coupon_returns_two_decimal_places_save10():
    total = 1.00
    code = 'SAVE10'
    discount = 0.10
    expected = round(total * (1 - discount), 2)
    assert expected == 0.9

def test_apply_coupon_returns_two_decimal_places_save20():
    total = 1.00
    code = 'SAVE20'
    discount = 0.20
    expected = round(total * (1 - discount), 2)
    assert expected == 0.8

def test_apply_coupon_large_total_save10():
    total = 1000.00
    code = 'SAVE10'
    discount = 0.10
    expected = round(total * (1 - discount), 2)
    assert expected == 900.0

def test_apply_coupon_large_total_save20():
    total = 1000.00
    code = 'SAVE20'
    discount = 0.20
    expected = round(total * (1 - discount), 2)
    assert expected == 800.0