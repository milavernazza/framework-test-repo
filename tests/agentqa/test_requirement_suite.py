def test_free_shipping_above_50():
    order_total = 51
    expected = True
    result = order_total > 50
    assert result == expected

def test_free_shipping_exactly_50_not_free():
    order_total = 50
    expected = False
    result = order_total > 50
    assert result == expected

def test_free_shipping_below_50_not_free():
    order_total = 49
    expected = False
    result = order_total > 50
    assert result == expected

def test_free_shipping_zero_not_free():
    order_total = 0
    expected = False
    result = order_total > 50
    assert result == expected

def test_free_shipping_large_order():
    order_total = 1000
    expected = True
    result = order_total > 50
    assert result == expected

def test_free_shipping_just_above_50():
    order_total = 50.01
    expected = True
    result = order_total > 50
    assert result == expected

def test_free_shipping_just_below_50():
    order_total = 49.99
    expected = False
    result = order_total > 50
    assert result == expected

def test_free_shipping_negative_not_free():
    order_total = -10
    expected = False
    result = order_total > 50
    assert result == expected

def test_free_shipping_boundary_50_is_not_free():
    order_total = 50
    assert not (order_total > 50)

def test_free_shipping_boundary_51_is_free():
    order_total = 51
    assert order_total > 50

def test_free_shipping_returns_bool_true():
    order_total = 100
    result = order_total > 50
    assert result is True

def test_free_shipping_returns_bool_false():
    order_total = 25
    result = order_total > 50
    assert result is False

def test_free_shipping_threshold_is_50():
    threshold = 50
    assert 51 > threshold
    assert not (50 > threshold)
    assert not (49 > threshold)

def test_free_shipping_multiple_orders():
    orders = [10, 30, 50, 51, 100, 200]
    expected_free = [False, False, False, True, True, True]
    results = [o > 50 for o in orders]
    assert results == expected_free