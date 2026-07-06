from shop.pricing import validate_tier
import pytest


def test_validate_tier_valid():
    assert validate_tier('gold') == 'gold'


def test_validate_tier_invalid():
    with pytest.raises(ValueError):
        validate_tier('platinum')
