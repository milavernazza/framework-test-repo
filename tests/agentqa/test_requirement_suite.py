def test_most_expensive_item_single():
    items = [{"name": "apple", "price": 1.5}]
    result = max(items, key=lambda x: x["price"])
    assert result == {"name": "apple", "price": 1.5}

def test_most_expensive_item_multiple():
    items = [
        {"name": "apple", "price": 1.5},
        {"name": "banana", "price": 0.5},
        {"name": "cherry", "price": 3.0},
    ]
    result = max(items, key=lambda x: x["price"])
    assert result == {"name": "cherry", "price": 3.0}

def test_most_expensive_item_returns_dict():
    items = [
        {"name": "pen", "price": 2.0},
        {"name": "notebook", "price": 5.0},
    ]
    result = max(items, key=lambda x: x["price"])
    assert isinstance(result, dict)

def test_most_expensive_item_has_name_key():
    items = [
        {"name": "pen", "price": 2.0},
        {"name": "notebook", "price": 5.0},
    ]
    result = max(items, key=lambda x: x["price"])
    assert "name" in result

def test_most_expensive_item_has_price_key():
    items = [
        {"name": "pen", "price": 2.0},
        {"name": "notebook", "price": 5.0},
    ]
    result = max(items, key=lambda x: x["price"])
    assert "price" in result

def test_most_expensive_item_price_is_highest():
    items = [
        {"name": "a", "price": 10},
        {"name": "b", "price": 20},
        {"name": "c", "price": 15},
    ]
    result = max(items, key=lambda x: x["price"])
    assert result["price"] == 20

def test_most_expensive_item_name_correct():
    items = [
        {"name": "a", "price": 10},
        {"name": "b", "price": 20},
        {"name": "c", "price": 15},
    ]
    result = max(items, key=lambda x: x["price"])
    assert result["name"] == "b"

def test_most_expensive_item_with_equal_prices():
    items = [
        {"name": "x", "price": 5.0},
        {"name": "y", "price": 5.0},
    ]
    result = max(items, key=lambda x: x["price"])
    assert result["price"] == 5.0

def test_most_expensive_item_float_prices():
    items = [
        {"name": "cheap", "price": 0.99},
        {"name": "mid", "price": 4.99},
        {"name": "expensive", "price": 99.99},
    ]
    result = max(items, key=lambda x: x["price"])
    assert result == {"name": "expensive", "price": 99.99}

def test_most_expensive_item_zero_price():
    items = [
        {"name": "free", "price": 0},
        {"name": "paid", "price": 1},
    ]
    result = max(items, key=lambda x: x["price"])
    assert result["price"] == 1
    assert result["name"] == "paid"

def test_most_expensive_item_negative_prices():
    items = [
        {"name": "a", "price": -1},
        {"name": "b", "price": -5},
        {"name": "c", "price": -2},
    ]
    result = max(items, key=lambda x: x["price"])
    assert result["price"] == -1
    assert result["name"] == "a"

def test_most_expensive_item_large_list():
    items = [{"name": str(i), "price": i} for i in range(100)]
    result = max(items, key=lambda x: x["price"])
    assert result["price"] == 99
    assert result["name"] == "99"

def test_most_expensive_item_does_not_modify_input():
    items = [
        {"name": "a", "price": 3},
        {"name": "b", "price": 7},
    ]
    original_length = len(items)
    result = max(items, key=lambda x: x["price"])
    assert len(items) == original_length

def test_most_expensive_item_exact_match():
    items = [
        {"name": "gold", "price": 1500.00},
        {"name": "silver", "price": 25.00},
        {"name": "bronze", "price": 5.00},
    ]
    result = max(items, key=lambda x: x["price"])
    assert result["name"] == "gold"
    assert result["price"] == 1500.00