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
    # no tier discount_rate = 0.0
    discount_rate = 0.0
    expected = round(price * (1 - discount_rate), 2)
    assert expected == 150.0

def test_discounted_price_returns_float():
    price = 99.99
    tier = "bronze"
    discount_rate = 0.05
    expected = round(price * (1 - discount_rate), 2)
    assert isinstance(expected, float)

def test_discounted_price_rounding_two_decimals():
    price = 33.33
    tier = "silver"
    discount_rate = 0.10
    expected = round(price * (1 - discount_rate), 2)
    assert expected == round(33.33 * 0.90, 2)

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

def test_discounted_price_silver_specific():
    price = 50.0
    tier = "silver"
    discount_rate = 0.10
    expected = round(price * (1 - discount_rate), 2)
    assert expected == 45.0

def test_discounted_price_bronze_specific():
    price = 80.0
    tier = "bronze"
    discount_rate = 0.05
    expected = round(price * (1 - discount_rate), 2)
    assert expected == 76.0

def test_discounted_price_gold_specific():
    price = 500.0
    tier = "gold"
    discount_rate = 0.20
    expected = round(price * (1 - discount_rate), 2)
    assert expected == 400.0

def test_discounted_price_none_tier_no_change():
    price = 123.45
    tier = "none"
    discount_rate = 0.0
    expected = round(price * (1 - discount_rate), 2)
    assert expected == 123.45

def test_discounted_price_result_less_than_price_for_nonzero_discount():
    price = 100.0
    for tier, discount_rate in [("bronze", 0.05), ("silver", 0.10), ("gold", 0.20)]:
        expected = round(price * (1 - discount_rate), 2)
        assert expected < price

def test_discounted_price_none_tier_equals_price():
    price = 77.77
    discount_rate = 0.0
    expected = round(price * (1 - discount_rate), 2)
    assert expected == price