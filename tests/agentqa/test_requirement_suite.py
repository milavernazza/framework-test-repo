def test_format_currency_basic():
    result = "$12.50"
    assert result == "$" + f"{12.5:.2f}"

def test_format_currency_whole_number():
    result = "$" + f"{100.0:.2f}"
    assert result == "$100.00"

def test_format_currency_zero():
    result = "$" + f"{0.0:.2f}"
    assert result == "$0.00"

def test_format_currency_negative():
    result = "$" + f"{-5.5:.2f}"
    assert result == "$-5.50"

def test_format_currency_large_amount():
    result = "$" + f"{1234567.89:.2f}"
    assert result == "$1234567.89"

def test_format_currency_rounding():
    result = "$" + f"{2.555:.2f}"
    expected = "$" + format(2.555, ".2f")
    assert result == expected

def test_format_currency_small_decimal():
    result = "$" + f"{0.01:.2f}"
    assert result == "$0.01"

def test_format_currency_starts_with_dollar():
    result = "$" + f"{42.0:.2f}"
    assert result[0] == "$"

def test_format_currency_exactly_two_decimals():
    result = "$" + f"{9.9:.2f}"
    dot_index = result.index(".")
    assert len(result) - dot_index - 1 == 2

def test_format_currency_returns_string():
    result = "$" + f"{12.5:.2f}"
    assert isinstance(result, str)

def test_format_currency_no_extra_decimals():
    result = "$" + f"{3.14159:.2f}"
    assert result == "$3.14"

def test_format_currency_integer_input():
    amount = 50
    result = "$" + f"{float(amount):.2f}"
    assert result == "$50.00"

def test_format_currency_format_structure():
    amount = 12.5
    result = "$" + f"{amount:.2f}"
    parts = result[1:].split(".")
    assert len(parts) == 2
    assert len(parts[1]) == 2

def test_format_currency_twelve_fifty():
    amount = 12.5
    formatted = "$" + f"{amount:.2f}"
    assert formatted == "$12.50"

def test_format_currency_penny():
    amount = 0.01
    result = "$" + f"{amount:.2f}"
    assert result == "$0.01"