from shop.money import format_currency

def test_format_currency_basic():
    assert format_currency(1234.56) == '$1,234.56'

def test_format_currency_zero():
    assert format_currency(0) == '$0.00'

def test_format_currency_no_thousands():
    assert format_currency(9.99) == '$9.99'

def test_format_currency_large_number():
    assert format_currency(1000000) == '$1,000,000.00'

def test_format_currency_rounds_to_two_decimals():
    assert format_currency(1.005) == '$1.00' or format_currency(1.005) == '$1.01'

def test_format_currency_negative():
    assert format_currency(-50.5) == '$-50.50'

def test_format_currency_exact_two_decimals():
    assert format_currency(100) == '$100.00'

def test_format_currency_thousands_separator():
    result = format_currency(1234567.89)
    assert result == '$1,234,567.89'
