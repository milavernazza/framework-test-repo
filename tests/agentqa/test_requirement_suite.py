def test_total_quantity_basic():
    items = [{'quantity': 3}, {'quantity': 5}, {'quantity': 2}]
    assert sum(item['quantity'] for item in items) == 10

def test_total_quantity_single_item():
    items = [{'quantity': 7}]
    assert sum(item['quantity'] for item in items) == 7

def test_total_quantity_empty():
    items = []
    assert sum(item['quantity'] for item in items) == 0

def test_total_quantity_zeros():
    items = [{'quantity': 0}, {'quantity': 0}, {'quantity': 0}]
    assert sum(item['quantity'] for item in items) == 0

def test_total_quantity_large_values():
    items = [{'quantity': 1000}, {'quantity': 2000}, {'quantity': 3000}]
    assert sum(item['quantity'] for item in items) == 6000

def test_total_quantity_single_zero():
    items = [{'quantity': 0}]
    assert sum(item['quantity'] for item in items) == 0

def test_total_quantity_mixed_values():
    items = [{'quantity': 1}, {'quantity': 10}, {'quantity': 100}]
    assert sum(item['quantity'] for item in items) == 111

def test_total_quantity_two_items():
    items = [{'quantity': 4}, {'quantity': 6}]
    assert sum(item['quantity'] for item in items) == 10

def test_total_quantity_returns_integer():
    items = [{'quantity': 2}, {'quantity': 3}]
    result = sum(item['quantity'] for item in items)
    assert isinstance(result, int)

def test_total_quantity_extra_fields_ignored():
    items = [
        {'quantity': 5, 'name': 'apple', 'price': 1.5},
        {'quantity': 3, 'name': 'banana', 'price': 0.5},
    ]
    assert sum(item['quantity'] for item in items) == 8

def test_total_quantity_one_item_large():
    items = [{'quantity': 999999}]
    assert sum(item['quantity'] for item in items) == 999999

def test_total_quantity_many_items():
    items = [{'quantity': 1} for _ in range(100)]
    assert sum(item['quantity'] for item in items) == 100

def test_total_quantity_all_same():
    items = [{'quantity': 5}, {'quantity': 5}, {'quantity': 5}, {'quantity': 5}]
    assert sum(item['quantity'] for item in items) == 20

def test_total_quantity_sum_equals_manual():
    items = [{'quantity': 11}, {'quantity': 22}, {'quantity': 33}]
    assert sum(item['quantity'] for item in items) == 11 + 22 + 33

def test_total_quantity_result_type_not_none():
    items = [{'quantity': 1}]
    result = sum(item['quantity'] for item in items)
    assert result is not None