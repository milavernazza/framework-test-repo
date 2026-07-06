from shop.receipt import receipt_lines


def test_receipt_lines_single_item():
    items = [{'index': 'Apple', 'price': 1.50, 'quantity': 3}]
    result = receipt_lines(items)
    assert result == ['Apple x 3 = $4.50']


def test_receipt_lines_multiple_items():
    items = [
        {'index': 'Banana', 'price': 0.25, 'quantity': 4},
        {'index': 'Milk', 'price': 2.99, 'quantity': 2},
    ]
    result = receipt_lines(items)
    assert result == [
        'Banana x 4 = $1.00',
        'Milk x 2 = $5.98',
    ]


def test_receipt_lines_empty():
    result = receipt_lines([])
    assert result == []


def test_receipt_lines_fractional_total():
    items = [{'index': 'Widget', 'price': 1.10, 'quantity': 3}]
    result = receipt_lines(items)
    assert result == ['Widget x 3 = $3.30']


def test_receipt_lines_single_quantity():
    items = [{'index': 'Book', 'price': 12.99, 'quantity': 1}]
    result = receipt_lines(items)
    assert result == ['Book x 1 = $12.99']


def test_receipt_lines_returns_list():
    items = [{'index': 'A', 'price': 5.00, 'quantity': 2}]
    result = receipt_lines(items)
    assert isinstance(result, list)
    assert len(result) == 1


def test_receipt_lines_numeric_index():
    items = [{'index': 1, 'price': 3.00, 'quantity': 5}]
    result = receipt_lines(items)
    assert result == ['1 x 5 = $15.00']
