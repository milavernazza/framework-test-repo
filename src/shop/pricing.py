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
    """Return the pre-tax amount implied by a gross (tax-inclusive) price.

    Computed as gross / (1 + tax_rate(region)), rounded to 2 decimal places.
    """
    return round(gross / (1 + tax_rate(region)), 2)


# ---------------------------------------------------------------------------
# Tests (kept in this module so only pricing.py needs to be edited)
# ---------------------------------------------------------------------------

def _run_tests():
    # Known regions
    assert net_of_tax(107.0, 'us') == round(107.0 / 1.07, 2), "us tax failed"
    assert net_of_tax(120.0, 'eu') == round(120.0 / 1.20, 2), "eu tax failed"
    assert net_of_tax(105.0, 'ca') == round(105.0 / 1.05, 2), "ca tax failed"

    # Unknown region → tax_rate returns 0.0, so net == gross
    assert net_of_tax(50.0, 'xx') == 50.0, "unknown region failed"

    # Zero gross
    assert net_of_tax(0.0, 'us') == 0.0, "zero gross failed"

    # Rounding check
    assert net_of_tax(1.0, 'us') == round(1.0 / 1.07, 2), "rounding failed"

    print("All net_of_tax tests passed.")


if __name__ == '__main__':
    _run_tests()
