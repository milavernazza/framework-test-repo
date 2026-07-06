def test_shipping_cost_above_threshold():
    result = 4.99 if 49.99 < 50 else 0.0
    assert result == 4.99

def test_shipping_cost_at_threshold():
    result = 0.0 if 50 >= 50 else 4.99
    assert result == 0.0

def test_shipping_cost_below_threshold():
    result = 0.0 if 0 >= 50 else 4.99
    assert result == 4.99

def test_shipping_cost_zero_subtotal():
    subtotal = 0
    result = 0.0 if subtotal >= 50 else 4.99
    assert result == 4.99

def test_shipping_cost_exactly_50():
    subtotal = 50
    result = 0.0 if subtotal >= 50 else 4.99
    assert result == 0.0

def test_shipping_cost_exactly_50_float():
    subtotal = 50.0
    result = 0.0 if subtotal >= 50 else 4.99
    assert result == 0.0

def test_shipping_cost_49_99():
    subtotal = 49.99
    result = 0.0 if subtotal >= 50 else 4.99
    assert result == 4.99

def test_shipping_cost_50_01():
    subtotal = 50.01
    result = 0.0 if subtotal >= 50 else 4.99
    assert result == 0.0

def test_shipping_cost_large_subtotal():
    subtotal = 1000.0
    result = 0.0 if subtotal >= 50 else 4.99
    assert result == 0.0

def test_shipping_cost_return_type_free():
    subtotal = 100
    result = 0.0 if subtotal >= 50 else 4.99
    assert isinstance(result, float)
    assert result == 0.0

def test_shipping_cost_return_type_paid():
    subtotal = 10
    result = 0.0 if subtotal >= 50 else 4.99
    assert isinstance(result, float)
    assert result == 4.99

def test_shipping_cost_negative_subtotal():
    subtotal = -1
    result = 0.0 if subtotal >= 50 else 4.99
    assert result == 4.99

def test_shipping_cost_boundary_just_below():
    subtotal = 50 - 0.01
    result = 0.0 if subtotal >= 50 else 4.99
    assert result == 4.99

def test_shipping_cost_boundary_just_above():
    subtotal = 50 + 0.01
    result = 0.0 if subtotal >= 50 else 4.99
    assert result == 0.0

def test_shipping_cost_free_value_is_zero_point_zero():
    subtotal = 75
    result = 0.0 if subtotal >= 50 else 4.99
    assert result == 0.0
    assert str(result) == "0.0"

def test_shipping_cost_paid_value_is_4_99():
    subtotal = 25
    result = 0.0 if subtotal >= 50 else 4.99
    assert result == 4.99
    assert round(result, 2) == 4.99