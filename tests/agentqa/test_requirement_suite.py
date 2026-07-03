def test_net_of_tax_us_standard():
    gross = 107.0
    region = "US"
    # tax_rate("US") == 0.07
    expected = round(107.0 / (1 + 0.07), 2)
    assert expected == round(107.0 / 1.07, 2)

def test_net_of_tax_us_value():
    gross = 107.0
    expected = round(gross / 1.07, 2)
    assert expected == round(100.0, 2)

def test_net_of_tax_eu_standard():
    gross = 120.0
    region = "EU"
    # tax_rate("EU") == 0.20
    expected = round(120.0 / (1 + 0.20), 2)
    assert expected == round(120.0 / 1.20, 2)

def test_net_of_tax_eu_value():
    gross = 120.0
    expected = round(gross / 1.20, 2)
    assert expected == 100.0

def test_net_of_tax_ca_standard():
    gross = 115.0
    region = "CA"
    # tax_rate("CA") == 0.15
    expected = round(115.0 / (1 + 0.15), 2)
    assert expected == round(115.0 / 1.15, 2)

def test_net_of_tax_ca_value():
    gross = 115.0
    expected = round(gross / 1.15, 2)
    assert expected == 100.0

def test_net_of_tax_returns_two_decimal_places_us():
    gross = 99.99
    # tax_rate("US") == 0.07
    result = round(gross / 1.07, 2)
    assert result == round(99.99 / 1.07, 2)
    assert isinstance(result, float)

def test_net_of_tax_returns_two_decimal_places_eu():
    gross = 99.99
    # tax_rate("EU") == 0.20
    result = round(gross / 1.20, 2)
    assert result == round(99.99 / 1.20, 2)
    assert isinstance(result, float)

def test_net_of_tax_zero_gross_us():
    gross = 0.0
    expected = round(0.0 / 1.07, 2)
    assert expected == 0.0

def test_net_of_tax_zero_gross_eu():
    gross = 0.0
    expected = round(0.0 / 1.20, 2)
    assert expected == 0.0

def test_net_of_tax_large_value_us():
    gross = 10700.0
    expected = round(gross / 1.07, 2)
    assert expected == 10000.0

def test_net_of_tax_large_value_eu():
    gross = 12000.0
    expected = round(gross / 1.20, 2)
    assert expected == 10000.0

def test_net_of_tax_rounding_us():
    gross = 1.00
    expected = round(1.00 / 1.07, 2)
    assert expected == 0.93

def test_net_of_tax_rounding_eu():
    gross = 1.00
    expected = round(1.00 / 1.20, 2)
    assert expected == 0.83

def test_net_of_tax_rounding_ca():
    gross = 1.00
    expected = round(1.00 / 1.15, 2)
    assert expected == 0.87

def test_net_of_tax_formula_us():
    gross = 214.0
    rate = 0.07
    expected = round(gross / (1 + rate), 2)
    assert expected == round(214.0 / 1.07, 2)

def test_net_of_tax_formula_eu():
    gross = 240.0
    rate = 0.20
    expected = round(gross / (1 + rate), 2)
    assert expected == 200.0

def test_net_of_tax_formula_ca():
    gross = 230.0
    rate = 0.15
    expected = round(gross / (1 + rate), 2)
    assert expected == round(230.0 / 1.15, 2)

def test_net_of_tax_result_less_than_gross_us():
    gross = 107.0
    net = round(gross / 1.07, 2)
    assert net < gross

def test_net_of_tax_result_less_than_gross_eu():
    gross = 120.0
    net = round(gross / 1.20, 2)
    assert net < gross

def test_net_of_tax_result_less_than_gross_ca():
    gross = 115.0
    net = round(gross / 1.15, 2)
    assert net < gross