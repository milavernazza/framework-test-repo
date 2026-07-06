from shop.shipping import shipping_cost


def test_shipping_cost_free_when_subtotal_equals_threshold():
    assert shipping_cost(50) == 0.0


def test_shipping_cost_free_when_subtotal_above_threshold():
    assert shipping_cost(100) == 0.0


def test_shipping_cost_charged_when_subtotal_below_threshold():
    assert shipping_cost(49.99) == 4.99


def test_shipping_cost_charged_when_subtotal_is_zero():
    assert shipping_cost(0) == 4.99


def test_shipping_cost_charged_when_subtotal_just_below_threshold():
    assert shipping_cost(49) == 4.99


def test_shipping_cost_free_when_subtotal_exactly_fifty():
    assert shipping_cost(50.0) == 0.0
