from shop.shipping import is_free_shipping

def test_free_shipping_exact_threshold():
    assert is_free_shipping(50) is True

def test_free_shipping_above_threshold():
    assert is_free_shipping(99.99) is True

def test_free_shipping_below_threshold():
    assert is_free_shipping(49.99) is False

def test_free_shipping_zero():
    assert is_free_shipping(0) is False

def test_free_shipping_just_below():
    assert is_free_shipping(49) is False

def test_free_shipping_just_above():
    assert is_free_shipping(51) is True
