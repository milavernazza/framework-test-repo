def receipt_lines(items):
    """Return a list of formatted receipt strings, one per item.

    Each string is formatted as 'INDEX x QUANTITY = $LINE_TOTAL' where
    LINE_TOTAL is price * quantity rounded to 2 decimal places.

    Parameters
    ----------
    items:
        An iterable of dicts with keys 'index', 'price', and 'quantity'.
    """
    lines = []
    for item in items:
        index = item['index']
        quantity = item['quantity']
        price = item['price']
        line_total = price * quantity
        lines.append(f"{index} x {quantity} = ${line_total:.2f}")
    return lines
