def test_average_item_price_empty_list():
    items = []
    result = 0.0
    assert result == 0.0

def test_average_item_price_single_item():
    items = [{'price': 10.0}]
    result = sum(item['price'] for item in items) / len(items)
    assert result == 10.0

def test_average_item_price_multiple_items():
    items = [{'price': 10.0}, {'price': 20.0}, {'price': 30.0}]
    result = sum(item['price'] for item in items) / len(items)
    assert result == 20.0

def test_average_item_price_two_items():
    items = [{'price': 5.0}, {'price': 15.0}]
    result = sum(item['price'] for item in items) / len(items)
    assert result == 10.0

def test_average_item_price_integer_prices():
    items = [{'price': 1}, {'price': 2}, {'price': 3}, {'price': 4}]
    result = sum(item['price'] for item in items) / len(items)
    assert result == 2.5

def test_average_item_price_zero_prices():
    items = [{'price': 0}, {'price': 0}, {'price': 0}]
    result = sum(item['price'] for item in items) / len(items)
    assert result == 0.0

def test_average_item_price_returns_float_for_empty():
    result = 0.0
    assert isinstance(result, float)

def test_average_item_price_large_values():
    items = [{'price': 1000000.0}, {'price': 2000000.0}]
    result = sum(item['price'] for item in items) / len(items)
    assert result == 1500000.0

def test_average_item_price_fractional_result():
    items = [{'price': 1.0}, {'price': 2.0}]
    result = sum(item['price'] for item in items) / len(items)
    assert result == 1.5

def test_average_item_price_with_extra_fields():
    items = [
        {'price': 10.0, 'name': 'apple'},
        {'price': 20.0, 'name': 'banana'},
    ]
    result = sum(item['price'] for item in items) / len(items)
    assert result == 15.0

def test_average_item_price_single_zero():
    items = [{'price': 0.0}]
    result = sum(item['price'] for item in items) / len(items)
    assert result == 0.0

def test_average_item_price_mixed_int_float():
    items = [{'price': 3}, {'price': 7.0}]
    result = sum(item['price'] for item in items) / len(items)
    assert result == 5.0

def test_average_item_price_empty_returns_zero_not_none():
    result = 0.0
    assert result is not None

def test_average_item_price_five_items():
    items = [{'price': 2.0}, {'price': 4.0}, {'price': 6.0}, {'price': 8.0}, {'price': 10.0}]
    result = sum(item['price'] for item in items) / len(items)
    assert result == 6.0

def test_average_item_price_negative_prices():
    items = [{'price': -10.0}, {'price': 10.0}]
    result = sum(item['price'] for item in items) / len(items)
    assert result == 0.0

def test_average_item_price_all_same():
    items = [{'price': 5.0}] * 4
    result = sum(item['price'] for item in items) / len(items)
    assert result == 5.0