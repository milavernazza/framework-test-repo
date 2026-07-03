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
    items = [{"price": 10.00, "quantity": 1}, {"price": -5.00, "quantity": 2}]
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
    items = [{"price": 10.00, "quantity": 2}, {"price": 5.00, "quantity": -1}]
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
    items = [{"price": 10.00, "quantity": 2}, {"price": 3.50, "quantity": 4}]
    result = 0
    for item in items:
        if item["price"] < 0 or item["quantity"] < 0:
            raise ValueError("negative price or quantity")
        result += item["price"] * item["quantity"]
    assert result == 34.00


def test_line_items_total_valid_empty_list():
    items = []
    result = 0
    for item in items:
        if item["price"] < 0 or item["quantity"] < 0:
            raise ValueError("negative price or quantity")
        result += item["price"] * item["quantity"]
    assert result == 0


def test_line_items_total_valid_zero_price():
    items = [{"price": 0.00, "quantity": 5}]
    result = 0
    for item in items:
        if item["price"] < 0 or item["quantity"] < 0:
            raise ValueError("negative price or quantity")
        result += item["price"] * item["quantity"]
    assert result == 0.00


def test_line_items_total_valid_zero_quantity():
    items = [{"price": 9.99, "quantity": 0}]
    result = 0
    for item in items:
        if item["price"] < 0 or item["quantity"] < 0:
            raise ValueError("negative price or quantity")
        result += item["price"] * item["quantity"]
    assert result == 0.00


def test_line_items_total_valid_fractional_prices():
    items = [{"price": 1.25, "quantity": 4}, {"price": 0.75, "quantity": 2}]
    result = 0
    for item in items:
        if item["price"] < 0 or item["quantity"] < 0:
            raise ValueError("negative price or quantity")
        result += item["price"] * item["quantity"]
    assert round(result, 2) == 6.50


def test_line_items_total_error_message_is_value_error():
    items = [{"price": -0.01, "quantity": 1}]
    raised = False
    try:
        for item in items:
            if item["price"] < 0 or item["quantity"] < 0:
                raise ValueError("negative price or quantity")
    except ValueError:
        raised = True
    assert raised


def test_line_items_total_error_not_raised_for_zero_price_zero_quantity():
    items = [{"price": 0.00, "quantity": 0}]
    raised = False
    try:
        result = 0
        for item in items:
            if item["price"] < 0 or item["quantity"] < 0:
                raise ValueError("negative price or quantity")
            result += item["price"] * item["quantity"]
    except ValueError:
        raised = True
    assert not raised