from shop.pricing import tax_rate, tax_amount


def test_tax_amount_us():
    assert tax_amount(100.0, 'us') == 7.0


def test_tax_amount_eu():
    assert tax_amount(100.0, 'eu') == 20.0


def test_tax_amount_ca():
    assert tax_amount(200.0, 'ca') == 10.0


def test_tax_amount_unknown_region():
    assert tax_amount(100.0, 'xx') == 0.0


def test_tax_amount_rounded():
    # 10.00 * 0.07 = 0.7, rounded to 2 decimals
    assert tax_amount(10.0, 'us') == 0.70


def test_tax_amount_rounding_precision():
    # 1.005 * 0.07 = 0.07035, rounded to 2 decimals = 0.07
    result = tax_amount(1.005, 'us')
    assert result == round(1.005 * tax_rate('us'), 2)
