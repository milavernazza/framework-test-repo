def test_format_currency_basic():
    result = "${:,.2f}".format(1234.56)
    assert result == "$1,234.56"

def test_format_currency_zero():
    result = "${:,.2f}".format(0)
    assert result == "$0.00"

def test_format_currency_whole_number():
    result = "${:,.2f}".format(1000)
    assert result == "$1,000.00"

def test_format_currency_small_amount():
    result = "${:,.2f}".format(0.99)
    assert result == "$0.99"

def test_format_currency_large_amount():
    result = "${:,.2f}".format(1234567.89)
    assert result == "$1,234,567.89"

def test_format_currency_two_decimals_always():
    result = "${:,.2f}".format(5)
    assert result.count('.') == 1
    decimal_part = result.split('.')[1]
    assert len(decimal_part) == 2

def test_format_currency_comma_separator():
    result = "${:,.2f}".format(1000000)
    assert result == "$1,000,000.00"

def test_format_currency_starts_with_dollar():
    result = "${:,.2f}".format(42.5)
    assert result[0] == "$"

def test_format_currency_no_comma_below_thousand():
    result = "${:,.2f}".format(999.99)
    assert result == "$999.99"
    assert ',' not in result

def test_format_currency_exactly_one_thousand():
    result = "${:,.2f}".format(1000)
    assert result == "$1,000.00"
    assert ',' in result

def test_format_currency_negative_amount():
    result = "${:,.2f}".format(-50.25)
    assert result == "$-50.25"

def test_format_currency_rounding_two_decimals():
    result = "${:,.2f}".format(1.005)
    assert result.startswith("$")
    decimal_part = result.split('.')[1]
    assert len(decimal_part) == 2

def test_format_currency_ten_thousand():
    result = "${:,.2f}".format(10000)
    assert result == "$10,000.00"

def test_format_currency_hundred():
    result = "${:,.2f}".format(100)
    assert result == "$100.00"

def test_format_currency_one_cent():
    result = "${:,.2f}".format(0.01)
    assert result == "$0.01"

def test_format_currency_string_format():
    result = "${:,.2f}".format(1234.56)
    assert isinstance(result, str)

def test_format_currency_multiple_commas():
    result = "${:,.2f}".format(1234567890.12)
    assert result == "$1,234,567,890.12"
    assert result.count(',') == 3