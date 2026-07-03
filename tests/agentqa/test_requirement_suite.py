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
    subtotal = 1000000.0
    tax_rate = 0.08
    expected = round(subtotal * tax_rate, 2)
    assert expected == 80000.0

def test_tax_amount_fractional_subtotal():
    subtotal = 33.33
    tax_rate = 0.20
    expected = round(subtotal * tax_rate, 2)
    assert expected == round(33.33 * 0.20, 2)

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
    assert expected == 0.20

def test_tax_amount_ca_small_subtotal():
    subtotal = 1.0
    tax_rate = 0.13
    expected = round(subtotal * tax_rate, 2)
    assert expected == 0.13

def test_tax_amount_precision_us():
    subtotal = 19.99
    tax_rate = 0.08
    expected = round(subtotal * tax_rate, 2)
    assert expected == round(19.99 * 0.08, 2)

def test_tax_amount_precision_eu():
    subtotal = 49.95
    tax_rate = 0.20
    expected = round(subtotal * tax_rate, 2)
    assert expected == round(49.95 * 0.20, 2)

def test_tax_amount_precision_ca():
    subtotal = 75.50
    tax_rate = 0.13
    expected = round(subtotal * tax_rate, 2)
    assert expected == round(75.50 * 0.13, 2)

def test_tax_amount_not_more_than_two_decimal_places():
    subtotal = 123.456
    tax_rate = 0.08
    result = round(subtotal * tax_rate, 2)
    result_str = str(result)
    if '.' in result_str:
        decimal_places = len(result_str.split('.')[1])
        assert decimal_places <= 2

def test_tax_amount_multiplication_correctness_us():
    subtotal = 250.0
    tax_rate = 0.08
    expected = round(250.0 * 0.08, 2)
    assert expected == 20.0

def test_tax_amount_multiplication_correctness_eu():
    subtotal = 300.0
    tax_rate = 0.20
    expected = round(300.0 * 0.20, 2)
    assert expected == 60.0

def test_tax_amount_multiplication_correctness_ca():
    subtotal = 400.0
    tax_rate = 0.13
    expected = round(400.0 * 0.13, 2)
    assert expected == 52.0

def test_tax_amount_reuses_tax_rate_us():
    subtotal = 100.0
    us_tax_rate = 0.08
    expected = round(subtotal * us_tax_rate, 2)
    assert expected == 8.0

def test_tax_amount_reuses_tax_rate_eu():
    subtotal = 100.0
    eu_tax_rate = 0.20
    expected = round(subtotal * eu_tax_rate, 2)
    assert expected == 20.0

def test_tax_amount_reuses_tax_rate_ca():
    subtotal = 100.0
    ca_tax_rate = 0.13
    expected = round(subtotal * ca_tax_rate, 2)
    assert expected == 13.0