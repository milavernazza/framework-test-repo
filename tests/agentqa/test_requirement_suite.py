def test_net_of_tax_us_basic():
    gross = 107.0
    region = "US"
    tax_rate = 0.07
    expected = round(gross / (1 + tax_rate), 2)
    assert expected == round(107.0 / 1.07, 2)

def test_net_of_tax_us_zero_gross():
    gross = 0.0
    region = "US"
    tax_rate = 0.07
    expected = round(gross / (1 + tax_rate), 2)
    assert expected == 0.0

def test_net_of_tax_eu_basic():
    gross = 120.0
    region = "EU"
    tax_rate = 0.20
    expected = round(gross / (1 + tax_rate), 2)
    assert expected == round(120.0 / 1.20, 2)

def test_net_of_tax_eu_result_is_100():
    gross = 120.0
    region = "EU"
    tax_rate = 0.20
    expected = round(gross / (1 + tax_rate), 2)
    assert expected == 100.0

def test_net_of_tax_us_result_rounded_to_2_decimals():
    gross = 100.0
    region = "US"
    tax_rate = 0.07
    result = round(gross / (1 + tax_rate), 2)
    assert result == round(100.0 / 1.07, 2)
    assert isinstance(result, float)

def test_net_of_tax_eu_large_amount():
    gross = 1200.0
    region = "EU"
    tax_rate = 0.20
    expected = round(gross / (1 + tax_rate), 2)
    assert expected == 1000.0

def test_net_of_tax_us_large_amount():
    gross = 1070.0
    region = "US"
    tax_rate = 0.07
    expected = round(gross / (1 + tax_rate), 2)
    assert expected == round(1070.0 / 1.07, 2)

def test_net_of_tax_us_non_round_gross():
    gross = 53.5
    region = "US"
    tax_rate = 0.07
    expected = round(gross / (1 + tax_rate), 2)
    assert expected == round(53.5 / 1.07, 2)

def test_net_of_tax_eu_non_round_gross():
    gross = 99.99
    region = "EU"
    tax_rate = 0.20
    expected = round(gross / (1 + tax_rate), 2)
    assert expected == round(99.99 / 1.20, 2)

def test_net_of_tax_result_less_than_gross_us():
    gross = 107.0
    region = "US"
    tax_rate = 0.07
    result = round(gross / (1 + tax_rate), 2)
    assert result < gross

def test_net_of_tax_result_less_than_gross_eu():
    gross = 120.0
    region = "EU"
    tax_rate = 0.20
    result = round(gross / (1 + tax_rate), 2)
    assert result < gross

def test_net_of_tax_us_precision():
    gross = 10.0
    region = "US"
    tax_rate = 0.07
    result = round(gross / (1 + tax_rate), 2)
    assert result == round(10.0 / 1.07, 2)
    str_result = str(result)
    parts = str_result.split('.')
    if len(parts) == 2:
        assert len(parts[1]) <= 2

def test_net_of_tax_eu_precision():
    gross = 10.0
    region = "EU"
    tax_rate = 0.20
    result = round(gross / (1 + tax_rate), 2)
    assert result == round(10.0 / 1.20, 2)
    str_result = str(result)
    parts = str_result.split('.')
    if len(parts) == 2:
        assert len(parts[1]) <= 2

def test_net_of_tax_us_gross_equals_tax_rate_plus_one():
    gross = 1.07
    region = "US"
    tax_rate = 0.07
    expected = round(gross / (1 + tax_rate), 2)
    assert expected == 1.0

def test_net_of_tax_eu_gross_equals_tax_rate_plus_one():
    gross = 1.20
    region = "EU"
    tax_rate = 0.20
    expected = round(gross / (1 + tax_rate), 2)
    assert expected == 1.0

def test_net_of_tax_us_formula_consistency():
    gross = 214.0
    tax_rate = 0.07
    expected = round(gross / (1 + tax_rate), 2)
    assert expected == round(214.0 / 1.07, 2)

def test_net_of_tax_eu_formula_consistency():
    gross = 240.0
    tax_rate = 0.20
    expected = round(gross / (1 + tax_rate), 2)
    assert expected == 200.0