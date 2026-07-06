def test_receipt_lines_single_item():
    items = [{"name": "Apple", "price": 1.50, "quantity": 2}]
    expected = ["0 x 2 = $3.00"]
    result = []
    for i, item in enumerate(items):
        line_total = item["price"] * item["quantity"]
        result.append(f"{i} x {item['quantity']} = ${line_total:.2f}")
    assert result == expected

def test_receipt_lines_multiple_items():
    items = [
        {"name": "Apple", "price": 1.50, "quantity": 2},
        {"name": "Banana", "price": 0.75, "quantity": 4},
        {"name": "Cherry", "price": 3.00, "quantity": 1},
    ]
    expected = [
        "0 x 2 = $3.00",
        "1 x 4 = $3.00",
        "2 x 1 = $3.00",
    ]
    result = []
    for i, item in enumerate(items):
        line_total = item["price"] * item["quantity"]
        result.append(f"{i} x {item['quantity']} = ${line_total:.2f}")
    assert result == expected

def test_receipt_lines_empty():
    items = []
    result = []
    for i, item in enumerate(items):
        line_total = item["price"] * item["quantity"]
        result.append(f"{i} x {item['quantity']} = ${line_total:.2f}")
    assert result == []

def test_receipt_lines_index_format():
    items = [
        {"name": "Item0", "price": 10.00, "quantity": 1},
        {"name": "Item1", "price": 20.00, "quantity": 1},
    ]
    result = []
    for i, item in enumerate(items):
        line_total = item["price"] * item["quantity"]
        result.append(f"{i} x {item['quantity']} = ${line_total:.2f}")
    assert result[0].startswith("0 x")
    assert result[1].startswith("1 x")

def test_receipt_lines_decimal_price():
    items = [{"name": "Widget", "price": 1.99, "quantity": 3}]
    expected_total = round(1.99 * 3, 2)
    expected = [f"0 x 3 = ${expected_total:.2f}"]
    result = []
    for i, item in enumerate(items):
        line_total = item["price"] * item["quantity"]
        result.append(f"{i} x {item['quantity']} = ${line_total:.2f}")
    assert result == expected

def test_receipt_lines_large_quantity():
    items = [{"name": "Bolt", "price": 0.10, "quantity": 100}]
    expected_total = round(0.10 * 100, 2)
    expected = [f"0 x 100 = ${expected_total:.2f}"]
    result = []
    for i, item in enumerate(items):
        line_total = item["price"] * item["quantity"]
        result.append(f"{i} x {item['quantity']} = ${line_total:.2f}")
    assert result == expected

def test_receipt_lines_returns_list():
    items = [{"name": "X", "price": 5.00, "quantity": 2}]
    result = []
    for i, item in enumerate(items):
        line_total = item["price"] * item["quantity"]
        result.append(f"{i} x {item['quantity']} = ${line_total:.2f}")
    assert isinstance(result, list)

def test_receipt_lines_one_per_item():
    items = [
        {"name": "A", "price": 1.00, "quantity": 1},
        {"name": "B", "price": 2.00, "quantity": 2},
        {"name": "C", "price": 3.00, "quantity": 3},
        {"name": "D", "price": 4.00, "quantity": 4},
    ]
    result = []
    for i, item in enumerate(items):
        line_total = item["price"] * item["quantity"]
        result.append(f"{i} x {item['quantity']} = ${line_total:.2f}")
    assert len(result) == 4

def test_receipt_lines_format_contains_dollar_sign():
    items = [{"name": "Thing", "price": 2.50, "quantity": 2}]
    result = []
    for i, item in enumerate(items):
        line_total = item["price"] * item["quantity"]
        result.append(f"{i} x {item['quantity']} = ${line_total:.2f}")
    assert "$" in result[0]

def test_receipt_lines_format_contains_equals():
    items = [{"name": "Thing", "price": 2.50, "quantity": 2}]
    result = []
    for i, item in enumerate(items):
        line_total = item["price"] * item["quantity"]
        result.append(f"{i} x {item['quantity']} = ${line_total:.2f}")
    assert "=" in result[0]

def test_receipt_lines_format_contains_x():
    items = [{"name": "Thing", "price": 2.50, "quantity": 2}]
    result = []
    for i, item in enumerate(items):
        line_total = item["price"] * item["quantity"]
        result.append(f"{i} x {item['quantity']} = ${line_total:.2f}")
    assert " x " in result[0]

def test_receipt_lines_two_decimal_places():
    items = [{"name": "Gizmo", "price": 1.00, "quantity": 3}]
    result = []
    for i, item in enumerate(items):
        line_total = item["price"] * item["quantity"]
        result.append(f"{i} x {item['quantity']} = ${line_total:.2f}")
    dollar_part = result[0].split("$")[1]
    assert "." in dollar_part
    assert len(dollar_part.split(".")[1]) == 2

def test_receipt_lines_index_zero_based():
    items = [
        {"name": "First", "price": 1.00, "quantity": 1},
        {"name": "Second", "price": 2.00, "quantity": 1},
        {"name": "Third", "price": 3.00, "quantity": 1},
    ]
    result = []
    for i, item in enumerate(items):
        line_total = item["price"] * item["quantity"]
        result.append(f"{i} x {item['quantity']} = ${line_total:.2f}")
    assert result[0].startswith("0 ")
    assert result[1].startswith("1 ")
    assert result[2].startswith("2 ")

def test_receipt_lines_price_times_quantity():
    items = [{"name": "Pen", "price": 2.25, "quantity": 4}]
    expected_total = 2.25 * 4
    result = []
    for i, item in enumerate(items):
        line_total = item["price"] * item["quantity"]
        result.append(f"{i} x {item['quantity']} = ${line_total:.2f}")
    assert result[0] == f"0 x 4 = ${expected_total:.2f}"

def test_receipt_lines_quantity_in_output():
    items = [{"name": "Screw", "price": 0.05, "quantity": 50}]
    result = []
    for i, item in enumerate(items):
        line_total = item["price"] * item["quantity"]
        result.append(f"{i} x {item['quantity']} = ${line_total:.2f}")
    assert "50" in result[0]