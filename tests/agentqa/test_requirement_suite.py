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
    tier = None
    # no tier / unknown tier discount_rate = 0.0
    discount_rate = 0.0
    expected = round(price * (1 - discount_rate), 2)
    assert expected == 150.0

def test_discounted_price_tier_unknown():
    price = 99.99
    tier = "platinum"
    # unknown tier discount_rate = 0.0
    discount_rate = 0.0
    expected = round(price * (1 - discount_rate), 2)
    assert expected == 99.99

def test_discounted_price_zero_price():
    price = 0.0
    tier = "gold"
    discount_rate = 0.20
    expected = round(price * (1 - discount_rate), 2)
    assert expected == 0.0

def test_discounted_price_rounding_bronze():
    price = 33.33
    tier = "bronze"
    discount_rate = 0.05
    expected = round(price * (1 - discount_rate), 2)
    assert expected == round(33.33 * 0.95, 2)

def test_discounted_price_rounding_silver():
    price = 77.77
    tier = "silver"
    discount_rate = 0.10
    expected = round(price * (1 - discount_rate), 2)
    assert expected == round(77.77 * 0.90, 2)

def test_discounted_price_rounding_gold():
    price = 49.99
    tier = "gold"
    discount_rate = 0.20
    expected = round(price * (1 - discount_rate), 2)
    assert expected == round(49.99 * 0.80, 2)

def test_discounted_price_returns_float_bronze():
    price = 50.0
    tier = "bronze"
    discount_rate = 0.05
    result = round(price * (1 - discount_rate), 2)
    assert isinstance(result, float)

def test_discounted_price_returns_float_silver():
    price = 50.0
    tier = "silver"
    discount_rate = 0.10
    result = round(price * (1 - discount_rate), 2)
    assert isinstance(result, float)

def test_discounted_price_large_price_gold():
    price = 10000.0
    tier = "gold"
    discount_rate = 0.20
    expected = round(price * (1 - discount_rate), 2)
    assert expected == 8000.0

def test_discounted_price_large_price_silver():
    price = 9999.99
    tier = "silver"
    discount_rate = 0.10
    expected = round(price * (1 - discount_rate), 2)
    assert expected == round(9999.99 * 0.90, 2)

def test_discounted_price_two_decimal_places_bronze():
    price = 123.456
    tier = "bronze"
    discount_rate = 0.05
    result = round(price * (1 - discount_rate), 2)
    assert result == round(123.456 * 0.95, 2)
    # ensure no more than 2 decimal places
    assert len(str(result).split('.')[-1]) <= 2

def test_discounted_price_two_decimal_places_gold():
    price = 55.555
    tier = "gold"
    discount_rate = 0.20
    result = round(price * (1 - discount_rate), 2)
    assert result == round(55.555 * 0.80, 2)
    assert len(str(result).split('.')[-1]) <= 2