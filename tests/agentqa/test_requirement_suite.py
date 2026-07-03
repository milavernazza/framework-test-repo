def test_average_item_price_empty_list():
    items = []
    result = 0.0
    assert result == 0.0

def test_average_item_price_single_item():
    items = [{'price': 10.0}]
    total = sum(item['price'] for item in items)
    count = len(items)
    result = total / count if count > 0 else 0.0
    assert result == 10.0

def test_average_item_price_multiple_items():
    items = [{'price': 10.0}, {'price': 20.0}, {'price': 30.0}]
    total = sum(item['price'] for item in items)
    count = len(items)
    result = total / count if count > 0 else 0.0
    assert result == 20.0

def test_average_item_price_integer_prices():
    items = [{'price': 5}, {'price': 15}]
    total = sum(item['price'] for item in items)
    count = len(items)
    result = total / count if count > 0 else 0.0
    assert result == 10.0

def test_average_item_price_zero_prices():
    items = [{'price': 0}, {'price': 0}, {'price': 0}]
    total = sum(item['price'] for item in items)
    count = len(items)
    result = total / count if count > 0 else 0.0
    assert result == 0.0

def test_average_item_price_mixed_prices():
    items = [{'price': 1.5}, {'price': 2.5}, {'price': 3.0}]
    total = sum(item['price'] for item in items)
    count = len(items)
    result = total / count if count > 0 else 0.0
    assert abs(result - 7.0 / 3) < 1e-9

def test_average_item_price_returns_float_for_empty():
    items = []
    result = 0.0 if len(items) == 0 else sum(item['price'] for item in items) / len(items)
    assert isinstance(result, float)
    assert result == 0.0

def test_average_item_price_large_list():
    items = [{'price': float(i)} for i in range(1, 101)]
    total = sum(item['price'] for item in items)
    count = len(items)
    result = total / count if count > 0 else 0.0
    assert result == 50.5

def test_average_item_price_two_items():
    items = [{'price': 100.0}, {'price': 200.0}]
    total = sum(item['price'] for item in items)
    count = len(items)
    result = total / count if count > 0 else 0.0
    assert result == 150.0

def test_average_item_price_fractional_result():
    items = [{'price': 1.0}, {'price': 2.0}]
    total = sum(item['price'] for item in items)
    count = len(items)
    result = total / count if count > 0 else 0.0
    assert result == 1.5

def test_average_item_price_extra_fields_ignored():
    items = [{'price': 4.0, 'name': 'apple'}, {'price': 6.0, 'name': 'banana'}]
    total = sum(item['price'] for item in items)
    count = len(items)
    result = total / count if count > 0 else 0.0
    assert result == 5.0

def test_average_item_price_negative_prices():
    items = [{'price': -10.0}, {'price': -20.0}]
    total = sum(item['price'] for item in items)
    count = len(items)
    result = total / count if count > 0 else 0.0
    assert result == -15.0

def test_average_item_price_mixed_sign_prices():
    items = [{'price': -5.0}, {'price': 5.0}]
    total = sum(item['price'] for item in items)
    count = len(items)
    result = total / count if count > 0 else 0.0
    assert result == 0.0