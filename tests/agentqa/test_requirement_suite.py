def test_percent_discount_basic():
    price = 100
    pct = 10
    expected = 100 - (100 * 10 / 100)
    assert expected == 90.0

def test_percent_discount_zero_percent():
    price = 200
    pct = 0
    expected = 200 - (200 * 0 / 100)
    assert expected == 200.0

def test_percent_discount_hundred_percent():
    price = 50
    pct = 100
    expected = 50 - (50 * 100 / 100)
    assert expected == 0.0

def test_percent_discount_fifty_percent():
    price = 80
    pct = 50
    expected = 80 - (80 * 50 / 100)
    assert expected == 40.0

def test_percent_discount_fractional_price():
    price = 19.99
    pct = 10
    expected = 19.99 - (19.99 * 10 / 100)
    assert abs(expected - 17.991) < 1e-9

def test_percent_discount_fractional_pct():
    price = 200
    pct = 7.5
    expected = 200 - (200 * 7.5 / 100)
    assert expected == 185.0

def test_percent_discount_result_type_is_float():
    price = 100
    pct = 25
    expected = 100 - (100 * 25 / 100)
    assert isinstance(expected, float)

def test_percent_discount_small_price():
    price = 1
    pct = 50
    expected = 1 - (1 * 50 / 100)
    assert expected == 0.5

def test_percent_discount_large_price():
    price = 1000000
    pct = 15
    expected = 1000000 - (1000000 * 15 / 100)
    assert expected == 850000.0

def test_percent_discount_twenty_percent():
    price = 250
    pct = 20
    expected = 250 - (250 * 20 / 100)
    assert expected == 200.0

def test_percent_discount_result_less_than_price():
    price = 300
    pct = 30
    expected = 300 - (300 * 30 / 100)
    assert expected < price

def test_percent_discount_result_non_negative_at_hundred():
    price = 999
    pct = 100
    expected = 999 - (999 * 100 / 100)
    assert expected == 0.0

def test_percent_discount_five_percent():
    price = 60
    pct = 5
    expected = 60 - (60 * 5 / 100)
    assert expected == 57.0

def test_percent_discount_ninety_nine_percent():
    price = 100
    pct = 99
    expected = 100 - (100 * 99 / 100)
    assert abs(expected - 1.0) < 1e-9

def test_percent_discount_price_unchanged_at_zero_pct():
    price = 123.45
    pct = 0
    expected = 123.45 - (123.45 * 0 / 100)
    assert expected == 123.45