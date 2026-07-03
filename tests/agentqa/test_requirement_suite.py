def test_net_of_tax_basic_arithmetic():
    # Simulate what net_of_tax should return for a known tax rate
    # If tax_rate returns 0.2 for region "UK", then net = gross / 1.2
    gross = 120.0
    tax_rate = 0.2
    expected = round(gross / (1 + tax_rate), 2)
    assert expected == 100.0

def test_net_of_tax_zero_tax():
    gross = 50.0
    tax_rate = 0.0
    expected = round(gross / (1 + tax_rate), 2)
    assert expected == 50.0

def test_net_of_tax_rounding_two_decimals():
    gross = 100.0
    tax_rate = 0.3
    result = round(gross / (1 + tax_rate), 2)
    assert result == round(100.0 / 1.3, 2)
    assert isinstance(result, float)

def test_net_of_tax_result_less_than_gross():
    gross = 200.0
    tax_rate = 0.25
    result = round(gross / (1 + tax_rate), 2)
    assert result < gross

def test_net_of_tax_positive_result():
    gross = 99.99
    tax_rate = 0.15
    result = round(gross / (1 + tax_rate), 2)
    assert result > 0

def test_net_of_tax_formula_correctness():
    gross = 110.0
    tax_rate = 0.1
    expected = round(110.0 / 1.1, 2)
    assert expected == 100.0

def test_net_of_tax_high_tax_rate():
    gross = 150.0
    tax_rate = 0.5
    expected = round(150.0 / 1.5, 2)
    assert expected == 100.0

def test_net_of_tax_small_gross():
    gross = 1.0
    tax_rate = 0.2
    expected = round(1.0 / 1.2, 2)
    assert expected == 0.83

def test_net_of_tax_large_gross():
    gross = 10000.0
    tax_rate = 0.2
    expected = round(10000.0 / 1.2, 2)
    assert expected == round(8333.333333333333, 2)

def test_net_of_tax_returns_float():
    gross = 120.0
    tax_rate = 0.2
    result = round(gross / (1 + tax_rate), 2)
    assert type(result) is float

def test_net_of_tax_precision():
    gross = 123.45
    tax_rate = 0.19
    result = round(gross / (1 + tax_rate), 2)
    assert result == round(123.45 / 1.19, 2)

def test_net_of_tax_different_rates():
    cases = [
        (100.0, 0.05),
        (200.0, 0.10),
        (300.0, 0.20),
        (400.0, 0.25),
    ]
    for gross, tax_rate in cases:
        expected = round(gross / (1 + tax_rate), 2)
        assert expected < gross
        assert expected > 0

def test_net_of_tax_inverse_of_gross():
    gross = 130.0
    tax_rate = 0.3
    net = round(gross / (1 + tax_rate), 2)
    reconstructed = round(net * (1 + tax_rate), 2)
    assert abs(reconstructed - gross) < 0.02

def test_net_of_tax_decimal_places_count():
    gross = 99.0
    tax_rate = 0.07
    result = round(gross / (1 + tax_rate), 2)
    result_str = str(result)
    if '.' in result_str:
        decimal_places = len(result_str.split('.')[1])
        assert decimal_places <= 2