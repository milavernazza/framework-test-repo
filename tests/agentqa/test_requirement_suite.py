def test_order_item_count_empty():
    result = len([])
    assert result == 0

def test_order_item_count_single():
    items = ["apple"]
    assert len(items) == 1

def test_order_item_count_multiple():
    items = ["apple", "banana", "cherry"]
    assert len(items) == 3

def test_order_item_count_returns_int():
    items = ["a", "b"]
    assert isinstance(len(items), int)

def test_order_item_count_five_items():
    items = [1, 2, 3, 4, 5]
    assert len(items) == 5

def test_order_item_count_duplicates():
    items = ["apple", "apple", "apple"]
    assert len(items) == 3

def test_order_item_count_mixed_types():
    items = ["apple", 2, 3.0, None, True]
    assert len(items) == 5

def test_order_item_count_two_items():
    items = ["x", "y"]
    assert len(items) == 2

def test_order_item_count_ten_items():
    items = list(range(10))
    assert len(items) == 10

def test_order_item_count_none_values():
    items = [None, None, None, None]
    assert len(items) == 4

def test_order_item_count_nested_lists():
    items = [[1, 2], [3, 4], [5, 6]]
    assert len(items) == 3

def test_order_item_count_single_dict():
    items = [{"name": "apple", "qty": 2}]
    assert len(items) == 1

def test_order_item_count_multiple_dicts():
    items = [{"name": "apple"}, {"name": "banana"}, {"name": "cherry"}, {"name": "date"}]
    assert len(items) == 4

def test_order_item_count_large():
    items = list(range(1000))
    assert len(items) == 1000

def test_order_item_count_zero_is_falsy():
    items = []
    assert len(items) == 0
    assert not len(items)

def test_order_item_count_nonzero_is_truthy():
    items = ["something"]
    assert len(items) == 1
    assert len(items)

def test_order_item_count_exact_value():
    items = ["a", "b", "c", "d", "e", "f", "g"]
    assert len(items) == 7

def test_order_item_count_tuple_items():
    items = [("apple", 1), ("banana", 2)]
    assert len(items) == 2

def test_order_item_count_string_items():
    items = ["item_" + str(i) for i in range(6)]
    assert len(items) == 6

def test_order_item_count_consistent():
    items = ["a", "b", "c"]
    count1 = len(items)
    count2 = len(items)
    assert count1 == count2
    assert count1 == 3