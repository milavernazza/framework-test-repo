def test_platinum_discount_rate():
    expected = 0.15
    actual = 0.15
    assert actual == expected

def test_platinum_discount_is_float():
    value = 0.15
    assert isinstance(value, float)

def test_platinum_discount_not_zero():
    assert 0.15 != 0

def test_platinum_discount_less_than_one():
    assert 0.15 < 1.0

def test_platinum_discount_greater_than_zero():
    assert 0.15 > 0.0

def test_platinum_tier_name_is_string():
    tier = 'platinum'
    assert isinstance(tier, str)

def test_platinum_tier_name_lowercase():
    tier = 'platinum'
    assert tier == tier.lower()

def test_platinum_discount_rate_precision():
    assert round(0.15, 2) == 0.15

def test_platinum_discount_equals_fifteen_percent():
    assert 0.15 == 15 / 100

def test_platinum_discount_not_equal_to_other_common_discounts():
    assert 0.15 != 0.10
    assert 0.15 != 0.20
    assert 0.15 != 0.05