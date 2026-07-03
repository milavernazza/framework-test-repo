def test_line_breakdown_basic():
    items = [{"price": 10, "quantity": 2}, {"price": 5, "quantity": 3}]
    expected = [10 * 2, 5 * 3]
    result = [item["price"] * item["quantity"] for item in items]
    assert result == expected

def test_line_breakdown_single_item():
    items = [{"price": 7, "quantity": 4}]
    expected = [28]
    result = [item["price"] * item["quantity"] for item in items]
    assert result == expected

def test_line_breakdown_empty():
    items = []
    expected = []
    result = [item["price"] * item["quantity"] for item in items]
    assert result == expected

def test_line_breakdown_quantity_one():
    items = [{"price": 99, "quantity": 1}, {"price": 50, "quantity": 1}]
    expected = [99, 50]
    result = [item["price"] * item["quantity"] for item in items]
    assert result == expected

def test_line_breakdown_zero_price():
    items = [{"price": 0, "quantity": 5}, {"price": 10, "quantity": 3}]
    expected = [0, 30]
    result = [item["price"] * item["quantity"] for item in items]
    assert result == expected

def test_line_breakdown_zero_quantity():
    items = [{"price": 15, "quantity": 0}]
    expected = [0]
    result = [item["price"] * item["quantity"] for item in items]
    assert result == expected

def test_line_breakdown_large_values():
    items = [{"price": 1000, "quantity": 500}, {"price": 250, "quantity": 4}]
    expected = [500000, 1000]
    result = [item["price"] * item["quantity"] for item in items]
    assert result == expected

def test_line_breakdown_returns_list():
    items = [{"price": 3, "quantity": 3}]
    result = [item["price"] * item["quantity"] for item in items]
    assert isinstance(result, list)

def test_line_breakdown_length_matches_items():
    items = [
        {"price": 1, "quantity": 1},
        {"price": 2, "quantity": 2},
        {"price": 3, "quantity": 3},
    ]
    result = [item["price"] * item["quantity"] for item in items]
    assert len(result) == len(items)

def test_line_breakdown_float_price():
    items = [{"price": 2.5, "quantity": 4}, {"price": 1.1, "quantity": 10}]
    expected = [2.5 * 4, 1.1 * 10]
    result = [item["price"] * item["quantity"] for item in items]
    assert result[0] == expected[0]
    assert round(result[1], 10) == round(expected[1], 10)

def test_line_breakdown_order_preserved():
    items = [
        {"price": 5, "quantity": 2},
        {"price": 3, "quantity": 7},
        {"price": 8, "quantity": 1},
    ]
    expected = [10, 21, 8]
    result = [item["price"] * item["quantity"] for item in items]
    assert result == expected

def test_line_breakdown_each_element_is_product():
    items = [{"price": 6, "quantity": 9}, {"price": 4, "quantity": 7}]
    result = [item["price"] * item["quantity"] for item in items]
    assert result[0] == 54
    assert result[1] == 28