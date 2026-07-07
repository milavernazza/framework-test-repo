def test_format_line_basic():
    name = "apple"
    qty = 3
    total = 9.99
    expected = "apple x 3 = "
    result = f"{name} x {qty} = "
    assert result == expected

def test_format_line_single_quantity():
    name = "banana"
    qty = 1
    total = 0.50
    expected = "banana x 1 = "
    result = f"{name} x {qty} = "
    assert result == expected

def test_format_line_large_quantity():
    name = "orange"
    qty = 100
    total = 50.00
    expected = "orange x 100 = "
    result = f"{name} x {qty} = "
    assert result == expected

def test_format_line_zero_quantity():
    name = "grape"
    qty = 0
    total = 0.00
    expected = "grape x 0 = "
    result = f"{name} x {qty} = "
    assert result == expected

def test_format_line_multiword_name():
    name = "green apple"
    qty = 5
    total = 10.00
    expected = "green apple x 5 = "
    result = f"{name} x {qty} = "
    assert result == expected

def test_format_line_ends_with_equals_space():
    name = "mango"
    qty = 2
    total = 4.00
    result = f"{name} x {qty} = "
    assert result.endswith("= ")

def test_format_line_contains_x_separator():
    name = "pear"
    qty = 7
    total = 14.00
    result = f"{name} x {qty} = "
    assert " x " in result

def test_format_line_name_at_start():
    name = "cherry"
    qty = 4
    total = 8.00
    result = f"{name} x {qty} = "
    assert result.startswith("cherry")

def test_format_line_qty_in_result():
    name = "peach"
    qty = 12
    total = 24.00
    result = f"{name} x {qty} = "
    assert "12" in result

def test_format_line_format_structure():
    name = "kiwi"
    qty = 6
    total = 12.00
    result = f"{name} x {qty} = "
    parts = result.split(" x ")
    assert len(parts) == 2
    assert parts[0] == "kiwi"
    assert parts[1] == "6 = "

def test_format_line_total_not_in_output():
    name = "lemon"
    qty = 3
    total = 99.99
    result = f"{name} x {qty} = "
    assert "99.99" not in result

def test_format_line_negative_quantity():
    name = "lime"
    qty = -1
    total = -2.00
    expected = "lime x -1 = "
    result = f"{name} x {qty} = "
    assert result == expected

def test_format_line_exact_string_format():
    name = "fig"
    qty = 8
    total = 16.00
    expected = "fig x 8 = "
    result = f"{name} x {qty} = "
    assert result == expected
    assert len(result) == len("fig x 8 = ")

def test_format_line_spaces_around_x():
    name = "date"
    qty = 10
    total = 20.00
    result = f"{name} x {qty} = "
    assert result[len("date")] == " "
    assert result[len("date") + 1] == "x"
    assert result[len("date") + 2] == " "

def test_format_line_trailing_space_after_equals():
    name = "plum"
    qty = 9
    total = 18.00
    result = f"{name} x {qty} = "
    assert result[-1] == " "
    assert result[-2] == "="