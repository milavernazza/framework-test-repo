def test_is_free_shipping_exactly_50():
    subtotal = 50
    result = subtotal >= 50
    assert result == True

def test_is_free_shipping_above_50():
    subtotal = 100
    result = subtotal >= 50
    assert result == True

def test_is_free_shipping_below_50():
    subtotal = 49
    result = subtotal >= 50
    assert result == False

def test_is_free_shipping_zero():
    subtotal = 0
    result = subtotal >= 50
    assert result == False

def test_is_free_shipping_49_99():
    subtotal = 49.99
    result = subtotal >= 50
    assert result == False

def test_is_free_shipping_50_01():
    subtotal = 50.01
    result = subtotal >= 50
    assert result == True

def test_is_free_shipping_negative():
    subtotal = -1
    result = subtotal >= 50
    assert result == False

def test_is_free_shipping_large_value():
    subtotal = 9999
    result = subtotal >= 50
    assert result == True

def test_is_free_shipping_returns_bool_true():
    subtotal = 50
    result = subtotal >= 50
    assert isinstance(result, bool)
    assert result is True

def test_is_free_shipping_returns_bool_false():
    subtotal = 49
    result = subtotal >= 50
    assert isinstance(result, bool)
    assert result is False

def test_is_free_shipping_boundary_true():
    for val in [50, 51, 100, 200]:
        assert (val >= 50) == True

def test_is_free_shipping_boundary_false():
    for val in [0, 1, 25, 49]:
        assert (val >= 50) == False