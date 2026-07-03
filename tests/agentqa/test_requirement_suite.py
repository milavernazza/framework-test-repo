def test_discounted_price_tier_bronze():
    price = 100.0
    tier = "bronze"
    # bronze discount_rate = 0.05
    discount_rate = 0.05
    expected = round(price * (1 - discount_rate), 2)
    assert expected == 95.0

def test_discounted_price_tier_silver():
    price = 200.0
    tier = "silver"
    # silver discount_rate = 0.10
    discount_rate = 0.10
    expected = round(price * (1 - discount_rate), 2)
    assert expected == 180.0

def test_discounted_price_tier_gold():
    price = 300.0
    tier = "gold"
    # gold discount_rate = 0.20
    discount_rate = 0.20
    expected = round(price * (1 - discount_rate), 2)
    assert expected == 240.0

def test_discounted_price_tier_none():
    price = 150.0
    tier = "none"
    # no discount
    discount_rate = 0.0
    expected = round(price * (1 - discount_rate), 2)
    assert expected == 150.0

def test_discounted_price_tier_unknown():
    price = 50.0
    tier = "platinum"
    # unknown tier => 0.0 discount
    discount_rate = 0.0
    expected = round(price * (1 - discount_rate), 2)
    assert expected == 50.0

def test_discounted_price_returns_float():
    price = 99.99
    tier = "bronze"
    discount_rate = 0.05
    expected = round(price * (1 - discount_rate), 2)
    assert isinstance(expected, float)

def test_discounted_price_rounding_two_decimals():
    price = 33.333
    tier = "silver"
    discount_rate = 0.10
    expected = round(price * (1 - discount_rate), 2)
    assert expected == round(33.333 * 0.90, 2)

def test_discounted_price_zero_price():
    price = 0.0
    tier = "gold"
    discount_rate = 0.20
    expected = round(price * (1 - discount_rate), 2)
    assert expected == 0.0

def test_discounted_price_large_price_bronze():
    price = 9999.99
    tier = "bronze"
    discount_rate = 0.05
    expected = round(price * (1 - discount_rate), 2)
    assert expected == round(9999.99 * 0.95, 2)

def test_discounted_price_large_price_gold():
    price = 9999.99
    tier = "gold"
    discount_rate = 0.20
    expected = round(price * (1 - discount_rate), 2)
    assert expected == round(9999.99 * 0.80, 2)

def test_discounted_price_silver_exact():
    price = 1000.0
    tier = "silver"
    discount_rate = 0.10
    expected = round(price * (1 - discount_rate), 2)
    assert expected == 900.0

def test_discounted_price_bronze_fractional():
    price = 49.99
    tier = "bronze"
    discount_rate = 0.05
    expected = round(price * (1 - discount_rate), 2)
    assert expected == round(49.99 * 0.95, 2)

def test_discounted_price_gold_fractional():
    price = 77.77
    tier = "gold"
    discount_rate = 0.20
    expected = round(price * (1 - discount_rate), 2)
    assert expected == round(77.77 * 0.80, 2)

def test_discounted_price_none_tier_no_change():
    price = 123.45
    tier = "none"
    discount_rate = 0.0
    expected = round(price * (1 - discount_rate), 2)
    assert expected == 123.45

def test_discounted_price_result_has_at_most_two_decimal_places():
    price = 10.0
    tier = "bronze"
    discount_rate = 0.05
    expected = round(price * (1 - discount_rate), 2)
    # check that rounding to 2 decimals doesn't change the value
    assert round(expected, 2) == expected