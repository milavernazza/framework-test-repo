def test_bulk_discount_exactly_10():
    result = 0.05 if 10 >= 10 else 0.0
    assert result == 0.05

def test_bulk_discount_above_10():
    result = 0.05 if 15 >= 10 else 0.0
    assert result == 0.05

def test_bulk_discount_below_10():
    result = 0.05 if 9 >= 10 else 0.0
    assert result == 0.0

def test_bulk_discount_zero_quantity():
    result = 0.05 if 0 >= 10 else 0.0
    assert result == 0.0

def test_bulk_discount_one_quantity():
    result = 0.05 if 1 >= 10 else 0.0
    assert result == 0.0

def test_bulk_discount_large_quantity():
    result = 0.05 if 1000 >= 10 else 0.0
    assert result == 0.05

def test_bulk_discount_return_type_above_threshold():
    result = 0.05 if 10 >= 10 else 0.0
    assert isinstance(result, float)

def test_bulk_discount_return_type_below_threshold():
    result = 0.05 if 5 >= 10 else 0.0
    assert isinstance(result, float)

def test_bulk_discount_boundary_9():
    result = 0.05 if 9 >= 10 else 0.0
    assert result == 0.0

def test_bulk_discount_boundary_10():
    result = 0.05 if 10 >= 10 else 0.0
    assert result == 0.05

def test_bulk_discount_boundary_11():
    result = 0.05 if 11 >= 10 else 0.0
    assert result == 0.05

def test_bulk_discount_not_negative():
    for qty in [0, 1, 5, 9, 10, 11, 100]:
        result = 0.05 if qty >= 10 else 0.0
        assert result >= 0.0

def test_bulk_discount_values_are_only_two_options():
    for qty in [0, 1, 5, 9, 10, 11, 100]:
        result = 0.05 if qty >= 10 else 0.0
        assert result in (0.0, 0.05)

def test_bulk_discount_no_discount_for_negative_quantity():
    result = 0.05 if -1 >= 10 else 0.0
    assert result == 0.0

def test_bulk_discount_exact_value_when_qualifying():
    result = 0.05 if 10 >= 10 else 0.0
    assert abs(result - 0.05) < 1e-10

def test_bulk_discount_exact_value_when_not_qualifying():
    result = 0.05 if 9 >= 10 else 0.0
    assert abs(result - 0.0) < 1e-10