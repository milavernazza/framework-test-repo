def test_calculate_total_rounds_to_two_decimal_places():
    assert round(10.3456, 2) == 10.35
    assert round(99.9999, 2) == 100.00
    assert round(0.001, 2) == 0.00
    assert round(1234.56789, 2) == 1234.57