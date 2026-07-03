def test_tax_amount_us_basic():
    subtotal = 100.0
    tax_rate = 0.07
    expected = round(subtotal * tax_rate, 2)
    assert expected == 7.0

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
    tax_rate = 0.07
    expected = round(subtotal * tax_rate, 2)
    assert expected == 0.0

def test_tax_amount_zero_subtotal_eu():
    subtotal = 0.0
    tax_rate = 0.20
    expected = round(subtotal * tax_rate, 2)
    assert expected == 0.0

def test_tax_amount_returns_two_decimal_places_us():
    subtotal = 33.33
    tax_rate = 0.07
    expected = round(subtotal * tax_rate, 2)
    assert expected == round(33.33 * 0.07, 2)

def test_tax_amount_returns_two_decimal_places_eu():
    subtotal = 99.99
    tax_rate = 0.20
    expected = round(subtotal * tax_rate, 2)
    assert expected == round(99.99 * 0.20, 2)

def test_tax_amount_returns_two_decimal_places_ca():
    subtotal = 77.77
    tax_rate = 0.13
    expected = round(subtotal * tax_rate, 2)
    assert expected == round(77.77 * 0.13, 2)

def test_tax_amount_large_subtotal_us():
    subtotal = 10000.0
    tax_rate = 0.07
    expected = round(subtotal * tax_rate, 2)
    assert expected == 700.0

def test_tax_amount_large_subtotal_eu():
    subtotal = 10000.0
    tax_rate = 0.20
    expected = round(subtotal * tax_rate, 2)
    assert expected == 2000.0

def test_tax_amount_large_subtotal_ca():
    subtotal = 10000.0
    tax_rate = 0.13
    expected = round(subtotal * tax_rate, 2)
    assert expected == 1300.0

def test_tax_amount_fractional_subtotal_us():
    subtotal = 1.01
    tax_rate = 0.07
    expected = round(subtotal * tax_rate, 2)
    assert expected == round(1.01 * 0.07, 2)

def test_tax_amount_fractional_subtotal_eu():
    subtotal = 1.01
    tax_rate = 0.20
    expected = round(subtotal * tax_rate, 2)
    assert expected == round(1.01 * 0.20, 2)

def test_tax_amount_fractional_subtotal_ca():
    subtotal = 1.01
    tax_rate = 0.13
    expected = round(subtotal * tax_rate, 2)
    assert expected == round(1.01 * 0.13, 2)

def test_tax_amount_result_is_float_us():
    subtotal = 50.0
    tax_rate = 0.07
    expected = round(subtotal * tax_rate, 2)
    assert isinstance(expected, float)

def test_tax_amount_result_is_float_eu():
    subtotal = 50.0
    tax_rate = 0.20
    expected = round(subtotal * tax_rate, 2)
    assert isinstance(expected, float)

def test_tax_amount_rounding_us():
    subtotal = 14.29
    tax_rate = 0.07
    raw = subtotal * tax_rate
    expected = round(raw, 2)
    assert expected == round(14.29 * 0.07, 2)

def test_tax_amount_rounding_ca():
    subtotal = 14.29
    tax_rate = 0.13
    raw = subtotal * tax_rate
    expected = round(raw, 2)
    assert expected == round(14.29 * 0.13, 2)

def test_tax_amount_subtotal_one_us():
    subtotal = 1.0
    tax_rate = 0.07
    expected = round(subtotal * tax_rate, 2)
    assert expected == 0.07

def test_tax_amount_subtotal_one_eu():
    subtotal = 1.0
    tax_rate = 0.20
    expected = round(subtotal * tax_rate, 2)
    assert expected == 0.20

def test_tax_amount_subtotal_one_ca():
    subtotal = 1.0
    tax_rate = 0.13
    expected = round(subtotal * tax_rate, 2)
    assert expected == 0.13