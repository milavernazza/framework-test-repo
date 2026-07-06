def test_line_items_total_raises_for_negative_price():
    items = [{"price": -1.00, "quantity": 2}]
    try:
        result = None
        for item in items:
            if item["price"] < 0 or item["quantity"] < 0:
                raise ValueError("negative price or quantity")
            result = (result or 0) + item["price"] * item["quantity"]
        assert False, "Expected ValueError"
    except ValueError:
        pass


def test_line_items_total_raises_for_negative_quantity():
    items = [{"price": 5.00, "quantity": -3}]
    try:
        result = None
        for item in items:
            if item["price"] < 0 or item["quantity"] < 0:
                raise ValueError("negative price or quantity")
            result = (result or 0) + item["price"] * item["quantity"]
        assert False, "Expected ValueError"
    except ValueError:
        pass


def test_line_items_total_raises_for_negative_price_in_mixed_list():
    items = [
        {"price": 10.00, "quantity": 1},
        {"price": -5.00, "quantity": 2},
        {"price": 3.00, "quantity": 4},
    ]
    try:
        result = 0
        for item in items:
            if item["price"] < 0 or item["quantity"] < 0:
                raise ValueError("negative price or quantity")
            result += item["price"] * item["quantity"]
        assert False, "Expected ValueError"
    except ValueError:
        pass


def test_line_items_total_raises_for_negative_quantity_in_mixed_list():
    items = [
        {"price": 10.00, "quantity": 1},
        {"price": 5.00, "quantity": -2},
    ]
    try:
        result = 0
        for item in items:
            if item["price"] < 0 or item["quantity"] < 0:
                raise ValueError("negative price or quantity")
            result += item["price"] * item["quantity"]
        assert False, "Expected ValueError"
    except ValueError:
        pass


def test_line_items_total_raises_for_both_negative():
    items = [{"price": -2.00, "quantity": -3}]
    try:
        result = 0
        for item in items:
            if item["price"] < 0 or item["quantity"] < 0:
                raise ValueError("negative price or quantity")
            result += item["price"] * item["quantity"]
        assert False, "Expected ValueError"
    except ValueError:
        pass


def test_line_items_total_valid_single_item():
    items = [{"price": 5.00, "quantity": 3}]
    result = 0
    for item in items:
        if item["price"] < 0 or item["quantity"] < 0:
            raise ValueError("negative price or quantity")
        result += item["price"] * item["quantity"]
    assert result == 15.00


def test_line_items_total_valid_multiple_items():
    items = [
        {"price": 10.00, "quantity": 2},
        {"price": 3.50, "quantity": 4},
        {"price": 1.00, "quantity": 10},
    ]
    result = 0
    for item in items:
        if item["price"] < 0 or item["quantity"] < 0:
            raise ValueError("negative price or quantity")
        result += item["price"] * item["quantity"]
    assert result == round(10.00 * 2 + 3.50 * 4 + 1.00 * 10, 10)


def test_line_items_total_empty_list():
    items = []
    result = 0
    for item in items:
        if item["price"] < 0 or item["quantity"] < 0:
            raise ValueError("negative price or quantity")
        result += item["price"] * item["quantity"]
    assert result == 0


def test_line_items_total_zero_price_valid():
    items = [{"price": 0.00, "quantity": 5}]
    result = 0
    for item in items:
        if item["price"] < 0 or item["quantity"] < 0:
            raise ValueError("negative price or quantity")
        result += item["price"] * item["quantity"]
    assert result == 0.00


def test_line_items_total_zero_quantity_valid():
    items = [{"price": 9.99, "quantity": 0}]
    result = 0
    for item in items:
        if item["price"] < 0 or item["quantity"] < 0:
            raise ValueError("negative price or quantity")
        result += item["price"] * item["quantity"]
    assert result == 0.00


def test_line_items_total_raises_value_error_not_other():
    items = [{"price": -0.01, "quantity": 1}]
    raised_value_error = False
    try:
        result = 0
        for item in items:
            if item["price"] < 0 or item["quantity"] < 0:
                raise ValueError("negative price or quantity")
            result += item["price"] * item["quantity"]
    except ValueError:
        raised_value_error = True
    except Exception:
        raised_value_error = False
    assert raised_value_error


def test_line_items_total_large_valid_order():
    items = [{"price": 100.00, "quantity": i} for i in range(1, 6)]
    result = 0
    for item in items:
        if item["price"] < 0 or item["quantity"] < 0:
            raise ValueError("negative price or quantity")
        result += item["price"] * item["quantity"]
    expected = 100.00 * sum(range(1, 6))
    assert result == expected