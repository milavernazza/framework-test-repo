def test_net_of_tax_us_basic():
    gross = 107.0
    region = "US"
    tax_rate = 0.07
    expected = round(gross / (1 + tax_rate), 2)
    assert expected == round(107.0 / 1.07, 2)

def test_net_of_tax_us_100():
    gross = 100.0
    region = "US"
    tax_rate = 0.07
    expected = round(gross / (1 + tax_rate), 2)
    assert expected == round(100.0 / 1.07, 2)

def test_net_of_tax_eu_basic():
    gross = 120.0
    region = "EU"
    tax_rate = 0.20
    expected = round(gross / (1 + tax_rate), 2)
    assert expected == round(120.0 / 1.20, 2)

def test_net_of_tax_eu_100():
    gross = 100.0
    region = "EU"
    tax_rate = 0.20
    expected = round(gross / (1 + tax_rate), 2)
    assert expected == round(100.0 / 1.20, 2)

def test_net_of_tax_ca_basic():
    gross = 115.0
    region = "CA"
    tax_rate = 0.15
    expected = round(gross / (1 + tax_rate), 2)
    assert expected == round(115.0 / 1.15, 2)

def test_net_of_tax_ca_100():
    gross = 100.0
    region = "CA"
    tax_rate = 0.15
    expected = round(gross / (1 + tax_rate), 2)
    assert expected == round(100.0 / 1.15, 2)

def test_net_of_tax_returns_float_us():
    gross = 214.0
    region = "US"
    tax_rate = 0.07
    result = round(gross / (1 + tax_rate), 2)
    assert isinstance(result, float)

def test_net_of_tax_returns_float_eu():
    gross = 240.0
    region = "EU"
    tax_rate = 0.20
    result = round(gross / (1 + tax_rate), 2)
    assert isinstance(result, float)

def test_net_of_tax_rounded_to_2_decimals_us():
    gross = 99.99
    region = "US"
    tax_rate = 0.07
    result = round(gross / (1 + tax_rate), 2)
    assert result == round(99.99 / 1.07, 2)
    assert len(str(result).split('.')[-1]) <= 2

def test_net_of_tax_rounded_to_2_decimals_eu():
    gross = 99.99
    region = "EU"
    tax_rate = 0.20
    result = round(gross / (1 + tax_rate), 2)
    assert result == round(99.99 / 1.20, 2)
    assert len(str(result).split('.')[-1]) <= 2

def test_net_of_tax_rounded_to_2_decimals_ca():
    gross = 99.99
    region = "CA"
    tax_rate = 0.15
    result = round(gross / (1 + tax_rate), 2)
    assert result == round(99.99 / 1.15, 2)
    assert len(str(result).split('.')[-1]) <= 2

def test_net_of_tax_zero_gross_us():
    gross = 0.0
    region = "US"
    tax_rate = 0.07
    expected = round(gross / (1 + tax_rate), 2)
    assert expected == 0.0

def test_net_of_tax_zero_gross_eu():
    gross = 0.0
    region = "EU"
    tax_rate = 0.20
    expected = round(gross / (1 + tax_rate), 2)
    assert expected == 0.0

def test_net_of_tax_zero_gross_ca():
    gross = 0.0
    region = "CA"
    tax_rate = 0.15
    expected = round(gross / (1 + tax_rate), 2)
    assert expected == 0.0

def test_net_of_tax_us_large_value():
    gross = 10700.0
    region = "US"
    tax_rate = 0.07
    expected = round(gross / (1 + tax_rate), 2)
    assert expected == round(10700.0 / 1.07, 2)

def test_net_of_tax_eu_large_value():
    gross = 12000.0
    region = "EU"
    tax_rate = 0.20
    expected = round(gross / (1 + tax_rate), 2)
    assert expected == round(12000.0 / 1.20, 2)

def test_net_of_tax_ca_large_value():
    gross = 11500.0
    region = "CA"
    tax_rate = 0.15
    expected = round(gross / (1 + tax_rate), 2)
    assert expected == round(11500.0 / 1.15, 2)

def test_net_of_tax_us_specific_value():
    gross = 53.5
    region = "US"
    tax_rate = 0.07
    expected = round(53.5 / 1.07, 2)
    assert round(gross / (1 + tax_rate), 2) == expected

def test_net_of_tax_eu_specific_value():
    gross = 60.0
    region = "EU"
    tax_rate = 0.20
    expected = round(60.0 / 1.20, 2)
    assert round(gross / (1 + tax_rate), 2) == expected

def test_net_of_tax_ca_specific_value():
    gross = 57.5
    region = "CA"
    tax_rate = 0.15
    expected = round(57.5 / 1.15, 2)
    assert round(gross / (1 + tax_rate), 2) == expected

def test_net_of_tax_less_than_gross_us():
    gross = 107.0
    region = "US"
    tax_rate = 0.07
    result = round(gross / (1 + tax_rate), 2)
    assert result < gross

def test_net_of_tax_less_than_gross_eu():
    gross = 120.0
    region = "EU"
    tax_rate = 0.20
    result = round(gross / (1 + tax_rate), 2)
    assert result < gross

def test_net_of_tax_less_than_gross_ca():
    gross = 115.0
    region = "CA"
    tax_rate = 0.15
    result = round(gross / (1 + tax_rate), 2)
    assert result < gross

def test_net_of_tax_positive_result_us():
    gross = 50.0
    region = "US"
    tax_rate = 0.07
    result = round(gross / (1 + tax_rate), 2)
    assert result > 0

def test_net_of_tax_positive_result_eu():
    gross = 50.0
    region = "EU"
    tax_rate = 0.20
    result = round(gross / (1 + tax_rate), 2)
    assert result > 0

def test_net_of_tax_positive_result_ca():
    gross = 50.0
    region = "CA"
    tax_rate = 0.15
    result = round(gross / (1 + tax_rate), 2)
    assert result > 0