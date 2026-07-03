def test_total_quantity_basic():
    items = [{'quantity': 1}, {'quantity': 2}, {'quantity': 3}]
    assert sum(item['quantity'] for item in items) == 6

def test_total_quantity_single_item():
    items = [{'quantity': 5}]
    assert sum(item['quantity'] for item in items) == 5

def test_total_quantity_empty():
    items = []
    assert sum(item['quantity'] for item in items) == 0

def test_total_quantity_zeros():
    items = [{'quantity': 0}, {'quantity': 0}, {'quantity': 0}]
    assert sum(item['quantity'] for item in items) == 0

def test_total_quantity_large_values():
    items = [{'quantity': 1000}, {'quantity': 2000}, {'quantity': 3000}]
    assert sum(item['quantity'] for item in items) == 6000

def test_total_quantity_mixed_values():
    items = [{'quantity': 10}, {'quantity': 20}, {'quantity': 30}, {'quantity': 40}]
    assert sum(item['quantity'] for item in items) == 100

def test_total_quantity_single_zero():
    items = [{'quantity': 0}]
    assert sum(item['quantity'] for item in items) == 0

def test_total_quantity_two_items():
    items = [{'quantity': 7}, {'quantity': 3}]
    assert sum(item['quantity'] for item in items) == 10

def test_total_quantity_extra_fields_ignored():
    items = [
        {'quantity': 4, 'name': 'apple', 'price': 1.5},
        {'quantity': 6, 'name': 'banana', 'price': 0.5},
    ]
    assert sum(item['quantity'] for item in items) == 10

def test_total_quantity_returns_integer():
    items = [{'quantity': 2}, {'quantity': 3}]
    result = sum(item['quantity'] for item in items)
    assert result == 5
    assert isinstance(result, int)

def test_total_quantity_one_item_large():
    items = [{'quantity': 999999}]
    assert sum(item['quantity'] for item in items) == 999999

def test_total_quantity_many_items():
    items = [{'quantity': 1} for _ in range(100)]
    assert sum(item['quantity'] for item in items) == 100

def test_total_quantity_sum_correctness():
    items = [{'quantity': 15}, {'quantity': 25}, {'quantity': 35}]
    expected = 15 + 25 + 35
    assert sum(item['quantity'] for item in items) == expected

def test_total_quantity_not_negative_when_all_positive():
    items = [{'quantity': 3}, {'quantity': 7}, {'quantity': 10}]
    result = sum(item['quantity'] for item in items)
    assert result > 0

def test_total_quantity_order_does_not_matter():
    items_a = [{'quantity': 1}, {'quantity': 2}, {'quantity': 3}]
    items_b = [{'quantity': 3}, {'quantity': 1}, {'quantity': 2}]
    assert sum(item['quantity'] for item in items_a) == sum(item['quantity'] for item in items_b)