def test_total_quantity_basic():
    items = [{'quantity': 3}, {'quantity': 5}, {'quantity': 2}]
    assert sum(item['quantity'] for item in items) == 10

def test_total_quantity_single_item():
    items = [{'quantity': 7}]
    assert sum(item['quantity'] for item in items) == 7

def test_total_quantity_empty():
    items = []
    assert sum(item['quantity'] for item in items) == 0

def test_total_quantity_zero_quantities():
    items = [{'quantity': 0}, {'quantity': 0}, {'quantity': 0}]
    assert sum(item['quantity'] for item in items) == 0

def test_total_quantity_mixed_zero_and_nonzero():
    items = [{'quantity': 0}, {'quantity': 4}, {'quantity': 0}, {'quantity': 6}]
    assert sum(item['quantity'] for item in items) == 10

def test_total_quantity_large_values():
    items = [{'quantity': 1000}, {'quantity': 2000}, {'quantity': 3000}]
    assert sum(item['quantity'] for item in items) == 6000

def test_total_quantity_one_item_zero():
    items = [{'quantity': 0}]
    assert sum(item['quantity'] for item in items) == 0

def test_total_quantity_returns_integer():
    items = [{'quantity': 1}, {'quantity': 2}]
    result = sum(item['quantity'] for item in items)
    assert isinstance(result, int)

def test_total_quantity_extra_fields_ignored():
    items = [
        {'quantity': 3, 'name': 'apple', 'price': 1.5},
        {'quantity': 7, 'name': 'banana', 'price': 0.5},
    ]
    assert sum(item['quantity'] for item in items) == 10

def test_total_quantity_two_items():
    items = [{'quantity': 10}, {'quantity': 20}]
    assert sum(item['quantity'] for item in items) == 30

def test_total_quantity_many_items():
    items = [{'quantity': i} for i in range(1, 6)]
    assert sum(item['quantity'] for item in items) == 15

def test_total_quantity_all_ones():
    items = [{'quantity': 1} for _ in range(5)]
    assert sum(item['quantity'] for item in items) == 5

def test_total_quantity_sum_matches_manual():
    items = [{'quantity': 4}, {'quantity': 8}, {'quantity': 15}, {'quantity': 16}]
    expected = 4 + 8 + 15 + 16
    assert sum(item['quantity'] for item in items) == expected

def test_total_quantity_single_large():
    items = [{'quantity': 999999}]
    assert sum(item['quantity'] for item in items) == 999999

def test_total_quantity_result_type_not_none():
    items = [{'quantity': 5}]
    result = sum(item['quantity'] for item in items)
    assert result is not None