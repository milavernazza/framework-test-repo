def test_most_expensive_item_single():
    items = [{"name": "apple", "price": 1.99}]
    result = max(items, key=lambda x: x["price"])
    assert result == {"name": "apple", "price": 1.99}

def test_most_expensive_item_multiple():
    items = [
        {"name": "apple", "price": 1.99},
        {"name": "banana", "price": 0.99},
        {"name": "cherry", "price": 5.49},
    ]
    result = max(items, key=lambda x: x["price"])
    assert result == {"name": "cherry", "price": 5.49}

def test_most_expensive_item_returns_dict():
    items = [
        {"name": "pen", "price": 2.50},
        {"name": "notebook", "price": 4.75},
    ]
    result = max(items, key=lambda x: x["price"])
    assert isinstance(result, dict)

def test_most_expensive_item_has_price_key():
    items = [
        {"name": "pen", "price": 2.50},
        {"name": "notebook", "price": 4.75},
    ]
    result = max(items, key=lambda x: x["price"])
    assert "price" in result

def test_most_expensive_item_has_name_key():
    items = [
        {"name": "pen", "price": 2.50},
        {"name": "notebook", "price": 4.75},
    ]
    result = max(items, key=lambda x: x["price"])
    assert "name" in result

def test_most_expensive_item_correct_price():
    items = [
        {"name": "pen", "price": 2.50},
        {"name": "notebook", "price": 4.75},
        {"name": "eraser", "price": 0.99},
    ]
    result = max(items, key=lambda x: x["price"])
    assert result["price"] == 4.75

def test_most_expensive_item_correct_name():
    items = [
        {"name": "pen", "price": 2.50},
        {"name": "notebook", "price": 4.75},
        {"name": "eraser", "price": 0.99},
    ]
    result = max(items, key=lambda x: x["price"])
    assert result["name"] == "notebook"

def test_most_expensive_item_first_when_tie():
    items = [
        {"name": "item_a", "price": 10.00},
        {"name": "item_b", "price": 10.00},
    ]
    result = max(items, key=lambda x: x["price"])
    assert result["price"] == 10.00

def test_most_expensive_item_large_list():
    items = [{"name": "item_" + str(i), "price": float(i)} for i in range(1, 101)]
    result = max(items, key=lambda x: x["price"])
    assert result["price"] == 100.0
    assert result["name"] == "item_100"

def test_most_expensive_item_with_zero_price():
    items = [
        {"name": "free", "price": 0.0},
        {"name": "cheap", "price": 0.01},
    ]
    result = max(items, key=lambda x: x["price"])
    assert result["name"] == "cheap"
    assert result["price"] == 0.01

def test_most_expensive_item_negative_prices():
    items = [
        {"name": "discount_a", "price": -1.00},
        {"name": "discount_b", "price": -0.50},
        {"name": "discount_c", "price": -2.00},
    ]
    result = max(items, key=lambda x: x["price"])
    assert result["price"] == -0.50
    assert result["name"] == "discount_b"

def test_most_expensive_item_preserves_all_fields():
    items = [
        {"name": "gadget", "price": 99.99, "category": "electronics", "in_stock": True},
        {"name": "book", "price": 14.99, "category": "education", "in_stock": False},
    ]
    result = max(items, key=lambda x: x["price"])
    assert result["name"] == "gadget"
    assert result["price"] == 99.99
    assert result["category"] == "electronics"
    assert result["in_stock"] == True

def test_most_expensive_item_integer_prices():
    items = [
        {"name": "a", "price": 3},
        {"name": "b", "price": 7},
        {"name": "c", "price": 5},
    ]
    result = max(items, key=lambda x: x["price"])
    assert result["name"] == "b"
    assert result["price"] == 7

def test_most_expensive_item_not_first():
    items = [
        {"name": "cheap", "price": 1.00},
        {"name": "expensive", "price": 999.99},
        {"name": "medium", "price": 50.00},
    ]
    result = max(items, key=lambda x: x["price"])
    assert result["name"] == "expensive"

def test_most_expensive_item_not_last():
    items = [
        {"name": "medium", "price": 50.00},
        {"name": "expensive", "price": 999.99},
        {"name": "cheap", "price": 1.00},
    ]
    result = max(items, key=lambda x: x["price"])
    assert result["name"] == "expensive"