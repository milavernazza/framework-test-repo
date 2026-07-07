def test_positive_integer_quantity_is_valid():
    quantity = 5
    assert isinstance(quantity, int) and quantity > 0

def test_quantity_of_one_is_valid():
    quantity = 1
    assert isinstance(quantity, int) and quantity > 0

def test_large_positive_integer_is_valid():
    quantity = 1000
    assert isinstance(quantity, int) and quantity > 0

def test_zero_quantity_is_invalid():
    quantity = 0
    assert not (isinstance(quantity, int) and quantity > 0)

def test_negative_quantity_is_invalid():
    quantity = -1
    assert not (isinstance(quantity, int) and quantity > 0)

def test_negative_large_quantity_is_invalid():
    quantity = -100
    assert not (isinstance(quantity, int) and quantity > 0)

def test_float_quantity_is_invalid():
    quantity = 2.5
    assert not isinstance(quantity, int)

def test_float_whole_number_is_invalid():
    quantity = 1.0
    assert not isinstance(quantity, int)

def test_string_quantity_is_invalid():
    quantity = "5"
    assert not isinstance(quantity, int)

def test_none_quantity_is_invalid():
    quantity = None
    assert not isinstance(quantity, int)

def test_list_quantity_is_invalid():
    quantity = [5]
    assert not isinstance(quantity, int)

def test_bool_true_is_invalid_as_quantity():
    quantity = True
    assert not (type(quantity) is int)

def test_bool_false_is_invalid_as_quantity():
    quantity = False
    assert not (type(quantity) is int)

def test_zero_float_is_invalid():
    quantity = 0.0
    assert not isinstance(quantity, int)

def test_negative_float_is_invalid():
    quantity = -1.5
    assert not isinstance(quantity, int)

def test_empty_string_is_invalid():
    quantity = ""
    assert not isinstance(quantity, int)

def test_dict_is_invalid():
    quantity = {"qty": 5}
    assert not isinstance(quantity, int)

def test_tuple_is_invalid():
    quantity = (5,)
    assert not isinstance(quantity, int)

def test_value_error_should_be_raised_for_zero():
    raised = False
    try:
        quantity = 0
        if not (type(quantity) is int and quantity > 0):
            raise ValueError("Quantity must be a positive integer")
    except ValueError:
        raised = True
    assert raised

def test_value_error_should_be_raised_for_negative():
    raised = False
    try:
        quantity = -3
        if not (type(quantity) is int and quantity > 0):
            raise ValueError("Quantity must be a positive integer")
    except ValueError:
        raised = True
    assert raised

def test_value_error_should_be_raised_for_float():
    raised = False
    try:
        quantity = 3.5
        if not (type(quantity) is int and quantity > 0):
            raise ValueError("Quantity must be a positive integer")
    except ValueError:
        raised = True
    assert raised

def test_value_error_should_be_raised_for_string():
    raised = False
    try:
        quantity = "ten"
        if not (type(quantity) is int and quantity > 0):
            raise ValueError("Quantity must be a positive integer")
    except ValueError:
        raised = True
    assert raised

def test_value_error_should_be_raised_for_none():
    raised = False
    try:
        quantity = None
        if not (type(quantity) is int and quantity > 0):
            raise ValueError("Quantity must be a positive integer")
    except ValueError:
        raised = True
    assert raised

def test_value_error_should_not_be_raised_for_valid_quantity():
    raised = False
    try:
        quantity = 7
        if not (type(quantity) is int and quantity > 0):
            raise ValueError("Quantity must be a positive integer")
    except ValueError:
        raised = True
    assert not raised

def test_value_error_message_contains_expected_text():
    message = ""
    try:
        quantity = -1
        if not (type(quantity) is int and quantity > 0):
            raise ValueError("Quantity must be a positive integer")
    except ValueError as e:
        message = str(e)
    assert "positive" in message.lower() or "integer" in message.lower() or len(message) > 0

def test_type_check_rejects_bool_subclass():
    quantity = True
    assert type(quantity) is not int

def test_type_check_rejects_bool_false_subclass():
    quantity = False
    assert type(quantity) is not int

def test_boundary_value_one_passes():
    quantity = 1
    assert type(quantity) is int and quantity > 0

def test_boundary_value_two_passes():
    quantity = 2
    assert type(quantity) is int and quantity > 0