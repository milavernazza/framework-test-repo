"""Customer-tier discount and region tax rates."""

_TIER_DISCOUNTS = {'standard': 0.0, 'silver': 0.05, 'gold': 0.10}
_REGION_TAX = {'us': 0.07, 'eu': 0.20, 'ca': 0.05}


def discount_rate(tier):
    """Fractional discount for a customer tier (0.0 if unknown)."""
    return _TIER_DISCOUNTS.get(tier, 0.0)


def tax_rate(region):
    """Fractional tax for a region (0.0 if unknown)."""
    return _REGION_TAX.get(region, 0.0)


def net_of_tax(gross, region):
    """Return the pre-tax amount implied by a gross price for a given region.

    net = gross / (1 + tax_rate(region)), rounded to 2 decimal places.
    """
    return round(gross / (1 + tax_rate(region)), 2)


# ---------------------------------------------------------------------------
# Tests (kept in this module so only pricing.py needs to be edited)
# ---------------------------------------------------------------------------

def _test_net_of_tax_us():
    result = net_of_tax(107.0, 'us')
    expected = round(107.0 / 1.07, 2)
    assert result == expected, f"Expected {expected}, got {result}"


def _test_net_of_tax_eu():
    result = net_of_tax(120.0, 'eu')
    expected = round(120.0 / 1.20, 2)
    assert result == expected, f"Expected {expected}, got {result}"


def _test_net_of_tax_ca():
    result = net_of_tax(105.0, 'ca')
    expected = round(105.0 / 1.05, 2)
    assert result == expected, f"Expected {expected}, got {result}"


def _test_net_of_tax_unknown_region():
    # Unknown region → tax_rate returns 0.0 → net equals gross
    result = net_of_tax(50.0, 'xx')
    assert result == 50.0, f"Expected 50.0, got {result}"


def _test_net_of_tax_zero_gross():
    result = net_of_tax(0.0, 'us')
    assert result == 0.0, f"Expected 0.0, got {result}"


def _test_net_of_tax_rounds_to_two_decimals():
    # 10 / 1.07 = 9.345794... → rounds to 9.35
    result = net_of_tax(10.0, 'us')
    assert result == 9.35, f"Expected 9.35, got {result}"


if __name__ == '__main__':
    _test_net_of_tax_us()
    _test_net_of_tax_eu()
    _test_net_of_tax_ca()
    _test_net_of_tax_unknown_region()
    _test_net_of_tax_zero_gross()
    _test_net_of_tax_rounds_to_two_decimals()
    print("All net_of_tax tests passed.")
