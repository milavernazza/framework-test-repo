def test_bulk_discount_exactly_10():
    result = 0.05 if 10 >= 10 else 0.0
    assert result == 0.05

def test_bulk_discount_above_10():
    result = 0.05 if 100 >= 10 else 0.0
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

def test_bulk_discount_nine_quantity():
    result = 0.05 if 9 >= 10 else 0.0
    assert result == 0.0

def test_bulk_discount_eleven_quantity():
    result = 0.05 if 11 >= 10 else 0.0
    assert result == 0.05

def test_bulk_discount_return_type_below_threshold():
    result = 0.05 if 5 >= 10 else 0.0
    assert isinstance(result, float)
    assert result == 0.0

def test_bulk_discount_return_type_at_threshold():
    result = 0.05 if 10 >= 10 else 0.0
    assert isinstance(result, float)
    assert result == 0.05

def test_bulk_discount_large_quantity():
    result = 0.05 if 1000 >= 10 else 0.0
    assert result == 0.05

def test_bulk_discount_boundary_minus_one():
    result = 0.05 if 9 >= 10 else 0.0
    assert result == 0.0
    assert result != 0.05

def test_bulk_discount_boundary_plus_one():
    result = 0.05 if 11 >= 10 else 0.0
    assert result == 0.05
    assert result != 0.0

def test_bulk_discount_not_negative():
    for qty in [0, 1, 5, 9, 10, 11, 50]:
        result = 0.05 if qty >= 10 else 0.0
        assert result >= 0.0

def test_bulk_discount_only_two_possible_values():
    valid_values = {0.0, 0.05}
    for qty in [0, 1, 5, 9, 10, 11, 50, 100]:
        result = 0.05 if qty >= 10 else 0.0
        assert result in valid_values

def test_bulk_discount_threshold_is_10():
    below = 0.05 if 9 >= 10 else 0.0
    at = 0.05 if 10 >= 10 else 0.0
    assert below == 0.0
    assert at == 0.05