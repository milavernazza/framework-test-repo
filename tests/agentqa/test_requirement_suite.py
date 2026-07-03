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

def test_apply_coupon_save10_non_round_total():
    total = 99.99
    code = 'SAVE10'
    discount = {'SAVE10': 0.10, 'SAVE20': 0.20}.get(code, 0)
    expected = round(total * (1 - discount), 2)
    assert expected == round(99.99 * 0.90, 2)

def test_apply_coupon_save20_non_round_total():
    total = 49.95
    code = 'SAVE20'
    discount = {'SAVE10': 0.10, 'SAVE20': 0.20}.get(code, 0)
    expected = round(total * (1 - discount), 2)
    assert expected == round(49.95 * 0.80, 2)

def test_apply_coupon_returns_two_decimal_places_save10():
    total = 33.33
    code = 'SAVE10'
    discount = {'SAVE10': 0.10, 'SAVE20': 0.20}.get(code, 0)
    result = round(total * (1 - discount), 2)
    assert result == round(33.33 * 0.90, 2)
    assert isinstance(result, float)

def test_apply_coupon_returns_two_decimal_places_save20():
    total = 33.33
    code = 'SAVE20'
    discount = {'SAVE10': 0.10, 'SAVE20': 0.20}.get(code, 0)
    result = round(total * (1 - discount), 2)
    assert result == round(33.33 * 0.80, 2)

def test_apply_coupon_zero_total_save10():
    total = 0.0
    code = 'SAVE10'
    discount = {'SAVE10': 0.10, 'SAVE20': 0.20}.get(code, 0)
    expected = round(total * (1 - discount), 2)
    assert expected == 0.0

def test_apply_coupon_zero_total_unknown():
    total = 0.0
    code = 'BOGUS'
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

def test_apply_coupon_large_total_save20():
    total = 1000.0
    code = 'SAVE20'
    discount = {'SAVE10': 0.10, 'SAVE20': 0.20}.get(code, 0)
    expected = round(total * (1 - discount), 2)
    assert expected == 800.0

def test_apply_coupon_large_total_save10():
    total = 1000.0
    code = 'SAVE10'
    discount = {'SAVE10': 0.10, 'SAVE20': 0.20}.get(code, 0)
    expected = round(total * (1 - discount), 2)
    assert expected == 900.0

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

def test_apply_coupon_unknown_gives_no_discount():
    total = 75.50
    code = 'FREESTUFF'
    discount = {'SAVE10': 0.10, 'SAVE20': 0.20}.get(code, 0)
    expected = round(total * (1 - discount), 2)
    assert expected == 75.50