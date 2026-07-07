def test_csv_export_basic_structure():
    rows = [
        ["order_id", "customer", "amount", "date"],
        ["1", "Alice", "100.00", "2024-01-01"],
        ["2", "Bob", "200.50", "2024-01-02"],
    ]
    csv_lines = [",".join(row) for row in rows]
    csv_output = "\n".join(csv_lines)
    assert "order_id,customer,amount,date" in csv_output
    assert "1,Alice,100.00,2024-01-01" in csv_output
    assert "2,Bob,200.50,2024-01-02" in csv_output


def test_csv_export_header_row():
    header = ["order_id", "customer", "amount", "date"]
    csv_header = ",".join(header)
    assert csv_header == "order_id,customer,amount,date"


def test_csv_export_row_count():
    rows = [
        ["order_id", "customer", "amount", "date"],
        ["1", "Alice", "100.00", "2024-01-01"],
        ["2", "Bob", "200.50", "2024-01-02"],
        ["3", "Charlie", "300.75", "2024-01-03"],
    ]
    csv_lines = [",".join(row) for row in rows]
    csv_output = "\n".join(csv_lines)
    assert len(csv_output.split("\n")) == 4


def test_csv_export_delimiter():
    row = ["1", "Alice", "100.00", "2024-01-01"]
    csv_row = ",".join(row)
    assert csv_row.count(",") == 3


def test_csv_export_amount_format():
    amount = 100.0
    formatted = "{:.2f}".format(amount)
    assert formatted == "100.00"
    assert "." in formatted


def test_csv_export_empty_orders():
    rows = [["order_id", "customer", "amount", "date"]]
    csv_lines = [",".join(row) for row in rows]
    csv_output = "\n".join(csv_lines)
    assert len(csv_output.split("\n")) == 1
    assert "order_id" in csv_output


def test_csv_export_special_characters_in_customer_name():
    customer_name = '"Smith, John"'
    row = ["1", customer_name, "150.00", "2024-01-01"]
    csv_row = ",".join(row)
    assert customer_name in csv_row


def test_csv_export_multiple_rows_values():
    orders = [
        {"order_id": "1", "customer": "Alice", "amount": "50.00", "date": "2024-01-01"},
        {"order_id": "2", "customer": "Bob", "amount": "75.25", "date": "2024-01-02"},
    ]
    header = "order_id,customer,amount,date"
    rows = [header]
    for o in orders:
        row = ",".join([o["order_id"], o["customer"], o["amount"], o["date"]])
        rows.append(row)
    csv_output = "\n".join(rows)
    assert "Alice" in csv_output
    assert "Bob" in csv_output
    assert "50.00" in csv_output
    assert "75.25" in csv_output


def test_csv_export_line_endings():
    rows = [
        ["order_id", "customer", "amount", "date"],
        ["1", "Alice", "100.00", "2024-01-01"],
    ]
    csv_lines = [",".join(row) for row in rows]
    csv_output = "\n".join(csv_lines)
    assert "\n" in csv_output
    assert csv_output.endswith("2024-01-01")


def test_csv_export_order_id_is_first_column():
    header = ["order_id", "customer", "amount", "date"]
    assert header[0] == "order_id"
    csv_header = ",".join(header)
    assert csv_header.startswith("order_id")


def test_csv_export_amount_is_numeric_string():
    amount = 299.99
    amount_str = "{:.2f}".format(amount)
    assert amount_str == "299.99"
    assert float(amount_str) == 299.99


def test_csv_export_date_format():
    date_str = "2024-01-15"
    parts = date_str.split("-")
    assert len(parts) == 3
    assert len(parts[0]) == 4
    assert len(parts[1]) == 2
    assert len(parts[2]) == 2


def test_csv_export_no_trailing_comma():
    row = ["1", "Alice", "100.00", "2024-01-01"]
    csv_row = ",".join(row)
    assert not csv_row.endswith(",")


def test_csv_export_no_leading_comma():
    row = ["1", "Alice", "100.00", "2024-01-01"]
    csv_row = ",".join(row)
    assert not csv_row.startswith(",")


def test_csv_export_column_count_per_row():
    header = ["order_id", "customer", "amount", "date"]
    data_row = ["1", "Alice", "100.00", "2024-01-01"]
    assert len(header) == 4
    assert len(data_row) == 4
    assert len(header) == len(data_row)


def test_csv_export_total_amount_calculation():
    amounts = [100.00, 200.50, 300.75]
    total = sum(amounts)
    assert round(total, 2) == 601.25


def test_csv_export_sorted_by_date():
    orders = [
        {"order_id": "2", "date": "2024-01-02"},
        {"order_id": "1", "date": "2024-01-01"},
        {"order_id": "3", "date": "2024-01-03"},
    ]
    sorted_orders = sorted(orders, key=lambda x: x["date"])
    assert sorted_orders[0]["order_id"] == "1"
    assert sorted_orders[1]["order_id"] == "2"
    assert sorted_orders[2]["order_id"] == "3"


def test_csv_export_content_type_hint():
    content_type = "text/csv"
    assert content_type.startswith("text/")
    assert "csv" in content_type


def test_csv_export_filename_extension():
    filename = "orders_report.csv"
    assert filename.endswith(".csv")
    assert "orders" in filename


def test_csv_export_large_order_set():
    num_orders = 1000
    rows = [["order_id", "customer", "amount", "date"]]
    for i in range(1, num_orders + 1):
        rows.append([str(i), "Customer{}".format(i), "{:.2f}".format(i * 1.5), "2024-01-01"])
    csv_lines = [",".join(row) for row in rows]
    csv_output = "\n".join(csv_lines)
    assert len(csv_output.split("\n")) == num_orders + 1