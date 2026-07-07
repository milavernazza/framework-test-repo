"""Customer-tier discount and region tax rates."""

_TIER_DISCOUNTS = {'standard': 0.0, 'silver': 0.05, 'gold': 0.10}
_REGION_TAX = {'us': 0.07, 'eu': 0.20, 'ca': 0.05}


def discount_rate(tier):
    """Fractional discount for a customer tier (0.0 if unknown)."""
    return _TIER_DISCOUNTS.get(tier, 0.0)


def tax_rate(region):
    """Fractional tax for a region (0.0 if unknown)."""
    return _REGION_TAX.get(region, 0.0)


def percent_discount(price, pct):
    """Return the discounted price after applying a percentage discount.

    Args:
        price: The original price.
        pct: The discount percentage (e.g. 10 for 10%).

    Returns:
        The price after the discount is applied.
    """
    return price * (1 - pct / 100)
