import csv
import io


def orders_to_csv(orders):
    """Export a list of order dicts to a CSV string.

    Each order dict is expected to have the following keys:
        - order_id
        - customer
        - total

    Returns a string containing the CSV representation of the orders.
    """
    output = io.StringIO()
    fieldnames = ['order_id', 'customer', 'total']
    writer = csv.DictWriter(output, fieldnames=fieldnames)
    writer.writeheader()
    for order in orders:
        writer.writerow({field: order.get(field, '') for field in fieldnames})
    return output.getvalue()
