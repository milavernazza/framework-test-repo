import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))

from shop.reports import orders_to_csv


def test_orders_to_csv_empty():
    result = orders_to_csv([])
    lines = result.strip().splitlines()
    assert lines == ['order_id,customer,total']


def test_orders_to_csv_single_order():
    orders = [{'order_id': '1', 'customer': 'Alice', 'total': '99.99'}]
    result = orders_to_csv(orders)
    lines = result.strip().splitlines()
    assert lines[0] == 'order_id,customer,total'
    assert lines[1] == '1,Alice,99.99'


def test_orders_to_csv_multiple_orders():
    orders = [
        {'order_id': '1', 'customer': 'Alice', 'total': '99.99'},
        {'order_id': '2', 'customer': 'Bob', 'total': '49.50'},
        {'order_id': '3', 'customer': 'Carol', 'total': '150.00'},
    ]
    result = orders_to_csv(orders)
    lines = result.strip().splitlines()
    assert len(lines) == 4
    assert lines[0] == 'order_id,customer,total'
    assert lines[1] == '1,Alice,99.99'
    assert lines[2] == '2,Bob,49.50'
    assert lines[3] == '3,Carol,150.00'


def test_orders_to_csv_missing_fields():
    orders = [{'order_id': '1', 'customer': 'Alice'}]
    result = orders_to_csv(orders)
    lines = result.strip().splitlines()
    assert lines[0] == 'order_id,customer,total'
    assert lines[1] == '1,Alice,'


def test_orders_to_csv_returns_string():
    result = orders_to_csv([])
    assert isinstance(result, str)


def test_orders_to_csv_header_always_present():
    result = orders_to_csv([])
    assert 'order_id' in result
    assert 'customer' in result
    assert 'total' in result
