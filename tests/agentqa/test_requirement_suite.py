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
    assert result["price"] == 99.99
    assert result["name"] == "expensive"

def test_most_expensive_item_zero_price():
    items = [
        {"name": "free", "price": 0},
        {"name": "paid", "price": 1},
    ]
    result = max(items, key=lambda x: x["price"])
    assert result["price"] == 1
    assert result["name"] == "paid"

def test_most_expensive_item_large_list():
    items = [{"name": str(i), "price": i} for i in range(100)]
    result = max(items, key=lambda x: x["price"])
    assert result["price"] == 99
    assert result["name"] == "99"

def test_most_expensive_item_negative_prices():
    items = [
        {"name": "a", "price": -1},
        {"name": "b", "price": -5},
        {"name": "c", "price": -2},
    ]
    result = max(items, key=lambda x: x["price"])
    assert result["price"] == -1
    assert result["name"] == "a"

def test_most_expensive_item_mixed_int_float():
    items = [
        {"name": "int_item", "price": 3},
        {"name": "float_item", "price": 3.5},
    ]
    result = max(items, key=lambda x: x["price"])
    assert result["price"] == 3.5
    assert result["name"] == "float_item"

def test_most_expensive_item_extra_fields():
    items = [
        {"name": "a", "price": 10, "quantity": 2},
        {"name": "b", "price": 50, "quantity": 1},
    ]
    result = max(items, key=lambda x: x["price"])
    assert result["price"] == 50
    assert result["name"] == "b"
    assert result["quantity"] == 1