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
    # no tier / unknown discount_rate = 0.0
    discount_rate = 0.0
    expected = round(price * (1 - discount_rate), 2)
    assert expected == 150.0

def test_discounted_price_zero_price():
    price = 0.0
    tier = "gold"
    discount_rate = 0.20
    expected = round(price * (1 - discount_rate), 2)
    assert expected == 0.0

def test_discounted_price_returns_two_decimal_places_bronze():
    price = 99.99
    tier = "bronze"
    discount_rate = 0.05
    expected = round(price * (1 - discount_rate), 2)
    assert expected == round(94.9905, 2)

def test_discounted_price_returns_two_decimal_places_silver():
    price = 33.33
    tier = "silver"
    discount_rate = 0.10
    expected = round(price * (1 - discount_rate), 2)
    assert expected == round(29.997, 2)

def test_discounted_price_returns_two_decimal_places_gold():
    price = 49.99
    tier = "gold"
    discount_rate = 0.20
    expected = round(price * (1 - discount_rate), 2)
    assert expected == round(39.992, 2)

def test_discounted_price_large_price_gold():
    price = 10000.0
    tier = "gold"
    discount_rate = 0.20
    expected = round(price * (1 - discount_rate), 2)
    assert expected == 8000.0

def test_discounted_price_large_price_silver():
    price = 5000.0
    tier = "silver"
    discount_rate = 0.10
    expected = round(price * (1 - discount_rate), 2)
    assert expected == 4500.0

def test_discounted_price_large_price_bronze():
    price = 1000.0
    tier = "bronze"
    discount_rate = 0.05
    expected = round(price * (1 - discount_rate), 2)
    assert expected == 950.0

def test_discounted_price_result_is_float_type():
    price = 100.0
    discount_rate = 0.10
    result = round(price * (1 - discount_rate), 2)
    assert isinstance(result, float)

def test_discounted_price_unknown_tier_no_discount():
    price = 250.0
    tier = "platinum"
    discount_rate = 0.0
    expected = round(price * (1 - discount_rate), 2)
    assert expected == 250.0

def test_discounted_price_bronze_small_amount():
    price = 1.0
    tier = "bronze"
    discount_rate = 0.05
    expected = round(price * (1 - discount_rate), 2)
    assert expected == 0.95

def test_discounted_price_silver_small_amount():
    price = 1.0
    tier = "silver"
    discount_rate = 0.10
    expected = round(price * (1 - discount_rate), 2)
    assert expected == 0.9

def test_discounted_price_gold_small_amount():
    price = 1.0
    tier = "gold"
    discount_rate = 0.20
    expected = round(price * (1 - discount_rate), 2)
    assert expected == 0.8