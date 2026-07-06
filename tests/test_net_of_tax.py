"""Tests for the net_of_tax function in src/shop/pricing.py."""

from shop.pricing import net_of_tax, tax_rate


def test_net_of_tax_us():
    gross = 107.0
    result = net_of_tax(gross, 'us')
    assert result == round(gross / (1 + tax_rate('us')), 2)


def test_net_of_tax_eu():
    gross = 120.0
    result = net_of_tax(gross, 'eu')
    assert result == round(gross / 1.20, 2)


def test_net_of_tax_ca():
    gross = 105.0
    result = net_of_tax(gross, 'ca')
    assert result == round(gross / 1.05, 2)


def test_net_of_tax_unknown_region_no_tax():
    gross = 50.0
    result = net_of_tax(gross, 'unknown')
    assert result == 50.0


def test_net_of_tax_zero_gross():
    assert net_of_tax(0.0, 'us') == 0.0


def test_net_of_tax_rounds_to_two_decimals():
    # 10 / 1.07 = 9.345794... rounds to 9.35
    result = net_of_tax(10.0, 'us')
    assert result == round(10.0 / 1.07, 2)
