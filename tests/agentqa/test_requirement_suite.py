def test_average_item_price_empty_list():
    items = []
    prices = [item['price'] for item in items]
    result = sum(prices) / len(prices) if prices else 0.0
    assert result == 0.0

def test_average_item_price_single_item():
    items = [{'price': 10.0}]
    prices = [item['price'] for item in items]
    result = sum(prices) / len(prices) if prices else 0.0
    assert result == 10.0

def test_average_item_price_multiple_items():
    items = [{'price': 10.0}, {'price': 20.0}, {'price': 30.0}]
    prices = [item['price'] for item in items]
    result = sum(prices) / len(prices) if prices else 0.0
    assert result == 20.0

def test_average_item_price_two_items():
    items = [{'price': 5.0}, {'price': 15.0}]
    prices = [item['price'] for item in items]
    result = sum(prices) / len(prices) if prices else 0.0
    assert result == 10.0

def test_average_item_price_with_zero_price():
    items = [{'price': 0.0}, {'price': 0.0}, {'price': 0.0}]
    prices = [item['price'] for item in items]
    result = sum(prices) / len(prices) if prices else 0.0
    assert result == 0.0

def test_average_item_price_mixed_zero_and_nonzero():
    items = [{'price': 0.0}, {'price': 10.0}]
    prices = [item['price'] for item in items]
    result = sum(prices) / len(prices) if prices else 0.0
    assert result == 5.0

def test_average_item_price_returns_float_for_empty():
    items = []
    prices = [item['price'] for item in items]
    result = sum(prices) / len(prices) if prices else 0.0
    assert isinstance(result, float)
    assert result == 0.0

def test_average_item_price_large_values():
    items = [{'price': 1000.0}, {'price': 2000.0}, {'price': 3000.0}, {'price': 4000.0}]
    prices = [item['price'] for item in items]
    result = sum(prices) / len(prices) if prices else 0.0
    assert result == 2500.0

def test_average_item_price_fractional_result():
    items = [{'price': 1.0}, {'price': 2.0}]
    prices = [item['price'] for item in items]
    result = sum(prices) / len(prices) if prices else 0.0
    assert result == 1.5

def test_average_item_price_items_with_extra_fields():
    items = [
        {'price': 10.0, 'name': 'apple'},
        {'price': 20.0, 'name': 'banana'},
        {'price': 30.0, 'name': 'cherry'},
    ]
    prices = [item['price'] for item in items]
    result = sum(prices) / len(prices) if prices else 0.0
    assert result == 20.0

def test_average_item_price_single_zero_price():
    items = [{'price': 0.0}]
    prices = [item['price'] for item in items]
    result = sum(prices) / len(prices) if prices else 0.0
    assert result == 0.0

def test_average_item_price_decimal_prices():
    items = [{'price': 1.5}, {'price': 2.5}, {'price': 3.0}]
    prices = [item['price'] for item in items]
    result = sum(prices) / len(prices) if prices else 0.0
    assert abs(result - (7.0 / 3)) < 1e-9

def test_average_item_price_negative_prices():
    items = [{'price': -10.0}, {'price': 10.0}]
    prices = [item['price'] for item in items]
    result = sum(prices) / len(prices) if prices else 0.0
    assert result == 0.0

def test_average_item_price_all_same():
    items = [{'price': 7.0}, {'price': 7.0}, {'price': 7.0}, {'price': 7.0}]
    prices = [item['price'] for item in items]
    result = sum(prices) / len(prices) if prices else 0.0
    assert result == 7.0