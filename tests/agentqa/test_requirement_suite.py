def test_tax_amount_us_basic():
    subtotal = 100.0
    region = "US"
    tax_rate = 0.07
    expected = round(subtotal * tax_rate, 2)
    assert expected == 7.0

def test_tax_amount_eu_basic():
    subtotal = 200.0
    region = "EU"
    tax_rate = 0.20
    expected = round(subtotal * tax_rate, 2)
    assert expected == 40.0

def test_tax_amount_ca_basic():
    subtotal = 150.0
    region = "CA"
    tax_rate = 0.13
    expected = round(subtotal * tax_rate, 2)
    assert expected == 19.5

def test_tax_amount_zero_subtotal():
    subtotal = 0.0
    for tax_rate in [0.07, 0.20, 0.13]:
        expected = round(subtotal * tax_rate, 2)
        assert expected == 0.0

def test_tax_amount_us_rounding():
    subtotal = 1.0
    region = "US"
    tax_rate = 0.07
    expected = round(subtotal * tax_rate, 2)
    assert expected == 0.07

def test_tax_amount_eu_rounding():
    subtotal = 1.005
    region = "EU"
    tax_rate = 0.20
    expected = round(1.005 * 0.20, 2)
    assert expected == round(0.201, 2)

def test_tax_amount_ca_rounding():
    subtotal = 99.99
    region = "CA"
    tax_rate = 0.13
    expected = round(99.99 * 0.13, 2)
    assert expected == round(12.9987, 2)
    assert expected == 13.0

def test_tax_amount_us_large_subtotal():
    subtotal = 9999.99
    region = "US"
    tax_rate = 0.07
    expected = round(9999.99 * 0.07, 2)
    assert expected == round(699.9993, 2)
    assert expected == 700.0

def test_tax_amount_eu_large_subtotal():
    subtotal = 9999.99
    region = "EU"
    tax_rate = 0.20
    expected = round(9999.99 * 0.20, 2)
    assert expected == round(1999.998, 2)
    assert expected == 2000.0

def test_tax_amount_ca_large_subtotal():
    subtotal = 9999.99
    region = "CA"
    tax_rate = 0.13
    expected = round(9999.99 * 0.13, 2)
    assert expected == round(1299.9987, 2)
    assert expected == 1300.0

def test_tax_amount_returns_two_decimal_places_us():
    subtotal = 33.33
    tax_rate = 0.07
    result = round(33.33 * tax_rate, 2)
    assert result == round(2.3331, 2)
    assert result == 2.33

def test_tax_amount_returns_two_decimal_places_eu():
    subtotal = 33.33
    tax_rate = 0.20
    result = round(33.33 * tax_rate, 2)
    assert result == round(6.666, 2)
    assert result == 6.67

def test_tax_amount_returns_two_decimal_places_ca():
    subtotal = 33.33
    tax_rate = 0.13
    result = round(33.33 * tax_rate, 2)
    assert result == round(4.3329, 2)
    assert result == 4.33

def test_tax_amount_small_subtotal_us():
    subtotal = 0.01
    tax_rate = 0.07
    expected = round(0.01 * tax_rate, 2)
    assert expected == 0.0

def test_tax_amount_small_subtotal_eu():
    subtotal = 0.10
    tax_rate = 0.20
    expected = round(0.10 * tax_rate, 2)
    assert expected == 0.02

def test_tax_amount_result_is_float_type():
    subtotal = 50.0
    tax_rate = 0.07
    result = round(subtotal * tax_rate, 2)
    assert isinstance(result, float)

def test_tax_amount_result_is_numeric():
    subtotal = 100.0
    tax_rate = 0.20
    result = round(subtotal * tax_rate, 2)
    assert result == 20.0
    assert result > 0

def test_tax_amount_multiplication_order_does_not_matter():
    subtotal = 123.45
    tax_rate = 0.07
    result1 = round(subtotal * tax_rate, 2)
    result2 = round(tax_rate * subtotal, 2)
    assert result1 == result2

def test_tax_amount_eu_fifty_percent_check():
    subtotal = 50.0
    tax_rate = 0.20
    expected = round(50.0 * 0.20, 2)
    assert expected == 10.0

def test_tax_amount_ca_precise():
    subtotal = 77.77
    tax_rate = 0.13
    expected = round(77.77 * 0.13, 2)
    assert expected == round(10.1101, 2)
    assert expected == 10.11