def shipping_cost(subtotal):
    """Return shipping cost based on order subtotal.
    
    Returns 0.0 if subtotal >= 50, otherwise 4.99.
    """
    if subtotal >= 50:
        return 0.0
    return 4.99
