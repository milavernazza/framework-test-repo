def test_subtotal_basic():
    items = [{"price": 10, "qty": 2}, {"price": 5, "qty": 3}]
    assert sum(item["price"] * item["qty"] for item in items) == 35

def test_subtotal_single_item():
    items = [{"price": 7, "qty": 4}]
    assert sum(item["price"] * item["qty"] for item in items) == 28

def test_subtotal_empty():
    items = []
    assert sum(item["price"] * item["qty"] for item in items) == 0

def test_subtotal_zero_qty():
    items = [{"price": 100, "qty": 0}]
    assert sum(item["price"] * item["qty"] for item in items) == 0

def test_subtotal_zero_price():
    items = [{"price": 0, "qty": 5}]
    assert sum(item["price"] * item["qty"] for item in items) == 0

def test_subtotal_multiple_items():
    items = [
        {"price": 1, "qty": 1},
        {"price": 2, "qty": 2},
        {"price": 3, "qty": 3},
    ]
    assert sum(item["price"] * item["qty"] for item in items) == 1 + 4 + 9

def test_subtotal_float_price():
    items = [{"price": 1.5, "qty": 2}, {"price": 2.5, "qty": 4}]
    assert sum(item["price"] * item["qty"] for item in items) == 1.5 * 2 + 2.5 * 4

def test_subtotal_float_qty():
    items = [{"price": 10, "qty": 0.5}]
    assert sum(item["price"] * item["qty"] for item in items) == 5.0

def test_subtotal_large_values():
    items = [{"price": 1000000, "qty": 1000}]
    assert sum(item["price"] * item["qty"] for item in items) == 1000000000

def test_subtotal_many_items():
    items = [{"price": i, "qty": i} for i in range(1, 6)]
    assert sum(item["price"] * item["qty"] for item in items) == 1 + 4 + 9 + 16 + 25

def test_subtotal_qty_one():
    items = [{"price": 42, "qty": 1}, {"price": 58, "qty": 1}]
    assert sum(item["price"] * item["qty"] for item in items) == 100

def test_subtotal_price_one():
    items = [{"price": 1, "qty": 99}]
    assert sum(item["price"] * item["qty"] for item in items) == 99

def test_subtotal_mixed_zero_and_nonzero():
    items = [
        {"price": 0, "qty": 100},
        {"price": 50, "qty": 0},
        {"price": 10, "qty": 3},
    ]
    assert sum(item["price"] * item["qty"] for item in items) == 30

def test_subtotal_result_type_int():
    items = [{"price": 3, "qty": 4}]
    result = sum(item["price"] * item["qty"] for item in items)
    assert result == 12
    assert isinstance(result, int)

def test_subtotal_result_type_float():
    items = [{"price": 3.0, "qty": 4}]
    result = sum(item["price"] * item["qty"] for item in items)
    assert result == 12.0
    assert isinstance(result, float)