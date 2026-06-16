import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from shop.checkout import calculate_total


def test_calculate_total_sums_line_items():
    items = [{'price': 10.0, 'quantity': 2}, {'price': 5.5, 'quantity': 1}]
    assert calculate_total(items) == 25.5
