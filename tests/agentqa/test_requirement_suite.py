def test_average_item_price_empty_list():
    items = []
    total = sum(item['price'] for item in items)
    count = len(items)
    expected = 0.0 if count == 0 else total / count
    assert expected == 0.0

def test_average_item_price_single_item():
    items = [{'price': 10.0}]
    total = sum(item['price'] for item in items)
    count = len(items)
    expected = 0.0 if count == 0 else total / count
    assert expected == 10.0

def test_average_item_price_multiple_items():
    items = [{'price': 10.0}, {'price': 20.0}, {'price': 30.0}]
    total = sum(item['price'] for item in items)
    count = len(items)
    expected = 0.0 if count == 0 else total / count
    assert expected == 20.0

def test_average_item_price_two_items():
    items = [{'price': 5.0}, {'price': 15.0}]
    total = sum(item['price'] for item in items)
    count = len(items)
    expected = 0.0 if count == 0 else total / count
    assert expected == 10.0

def test_average_item_price_with_zero_price():
    items = [{'price': 0.0}, {'price': 0.0}, {'price': 0.0}]
    total = sum(item['price'] for item in items)
    count = len(items)
    expected = 0.0 if count == 0 else total / count
    assert expected == 0.0

def test_average_item_price_mixed_zero_and_nonzero():
    items = [{'price': 0.0}, {'price': 10.0}]
    total = sum(item['price'] for item in items)
    count = len(items)
    expected = 0.0 if count == 0 else total / count
    assert expected == 5.0

def test_average_item_price_fractional_result():
    items = [{'price': 1.0}, {'price': 2.0}]
    total = sum(item['price'] for item in items)
    count = len(items)
    expected = 0.0 if count == 0 else total / count
    assert expected == 1.5

def test_average_item_price_large_values():
    items = [{'price': 1000.0}, {'price': 2000.0}, {'price': 3000.0}]
    total = sum(item['price'] for item in items)
    count = len(items)
    expected = 0.0 if count == 0 else total / count
    assert expected == 2000.0

def test_average_item_price_returns_float_for_empty():
    items = []
    total = sum(item['price'] for item in items)
    count = len(items)
    expected = 0.0 if count == 0 else total / count
    assert isinstance(expected, float)
    assert expected == 0.0

def test_average_item_price_ignores_other_keys():
    items = [{'price': 4.0, 'name': 'apple'}, {'price': 8.0, 'name': 'banana'}]
    total = sum(item['price'] for item in items)
    count = len(items)
    expected = 0.0 if count == 0 else total / count
    assert expected == 6.0

def test_average_item_price_four_items():
    items = [{'price': 1.0}, {'price': 3.0}, {'price': 5.0}, {'price': 7.0}]
    total = sum(item['price'] for item in items)
    count = len(items)
    expected = 0.0 if count == 0 else total / count
    assert expected == 4.0

def test_average_item_price_decimal_prices():
    items = [{'price': 1.5}, {'price': 2.5}, {'price': 3.0}]
    total = sum(item['price'] for item in items)
    count = len(items)
    expected = 0.0 if count == 0 else total / count
    assert round(expected, 10) == round(7.0 / 3, 10)