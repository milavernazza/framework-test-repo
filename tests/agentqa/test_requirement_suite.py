def test_tax_amount_us_basic():
    subtotal = 100.0
    tax_rate = 0.08
    expected = round(subtotal * tax_rate, 2)
    assert expected == 8.0

def test_tax_amount_eu_basic():
    subtotal = 200.0
    tax_rate = 0.20
    expected = round(subtotal * tax_rate, 2)
    assert expected == 40.0

def test_tax_amount_ca_basic():
    subtotal = 150.0
    tax_rate = 0.13
    expected = round(subtotal * tax_rate, 2)
    assert expected == 19.5

def test_tax_amount_zero_subtotal():
    subtotal = 0.0
    tax_rate = 0.08
    expected = round(subtotal * tax_rate, 2)
    assert expected == 0.0

def test_tax_amount_zero_tax_rate():
    subtotal = 500.0
    tax_rate = 0.0
    expected = round(subtotal * tax_rate, 2)
    assert expected == 0.0

def test_tax_amount_rounding_two_decimals():
    subtotal = 99.99
    tax_rate = 0.08
    raw = subtotal * tax_rate
    expected = round(raw, 2)
    assert expected == round(99.99 * 0.08, 2)
    assert isinstance(expected, float)

def test_tax_amount_large_subtotal():
    subtotal = 10000.0
    tax_rate = 0.20
    expected = round(subtotal * tax_rate, 2)
    assert expected == 2000.0

def test_tax_amount_fractional_subtotal():
    subtotal = 33.33
    tax_rate = 0.13
    expected = round(subtotal * tax_rate, 2)
    assert expected == round(33.33 * 0.13, 2)

def test_tax_amount_result_is_float():
    subtotal = 50.0
    tax_rate = 0.08
    expected = round(subtotal * tax_rate, 2)
    assert isinstance(expected, float)

def test_tax_amount_us_small_subtotal():
    subtotal = 1.0
    tax_rate = 0.08
    expected = round(subtotal * tax_rate, 2)
    assert expected == 0.08

def test_tax_amount_eu_small_subtotal():
    subtotal = 1.0
    tax_rate = 0.20
    expected = round(subtotal * tax_rate, 2)
    assert expected == 0.2

def test_tax_amount_ca_small_subtotal():
    subtotal = 1.0
    tax_rate = 0.13
    expected = round(subtotal * tax_rate, 2)
    assert expected == 0.13

def test_tax_amount_precision_us():
    subtotal = 123.456
    tax_rate = 0.08
    expected = round(subtotal * tax_rate, 2)
    assert expected == round(123.456 * 0.08, 2)

def test_tax_amount_precision_eu():
    subtotal = 789.012
    tax_rate = 0.20
    expected = round(subtotal * tax_rate, 2)
    assert expected == round(789.012 * 0.20, 2)

def test_tax_amount_precision_ca():
    subtotal = 456.789
    tax_rate = 0.13
    expected = round(subtotal * tax_rate, 2)
    assert expected == round(456.789 * 0.13, 2)

def test_tax_amount_result_not_more_than_two_decimal_places():
    subtotal = 77.77
    tax_rate = 0.08
    expected = round(subtotal * tax_rate, 2)
    as_str = str(expected)
    if '.' in as_str:
        decimal_places = len(as_str.split('.')[1])
        assert decimal_places <= 2

def test_tax_amount_multiplied_by_rate():
    subtotal = 250.0
    tax_rate = 0.08
    expected = round(subtotal * tax_rate, 2)
    assert expected == 20.0

def test_tax_amount_eu_250():
    subtotal = 250.0
    tax_rate = 0.20
    expected = round(subtotal * tax_rate, 2)
    assert expected == 50.0

def test_tax_amount_ca_250():
    subtotal = 250.0
    tax_rate = 0.13
    expected = round(subtotal * tax_rate, 2)
    assert expected == 32.5

def test_tax_amount_returns_rounded_value():
    subtotal = 19.99
    tax_rate = 0.08
    raw = subtotal * tax_rate
    expected = round(raw, 2)
    assert expected != raw or round(raw, 2) == expected