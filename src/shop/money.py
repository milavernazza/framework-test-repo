def format_currency(amount):
    """Format a numeric amount as a currency string like '$1,234.56'."""
    return '${:,.2f}'.format(amount)
