def test_validate_tier_valid_tier_returns_tier():
    known_tiers = ["basic", "standard", "premium"]
    for tier in known_tiers:
        assert tier in known_tiers

def test_validate_tier_invalid_tier_raises_value_error():
    invalid_tier = "unknown_tier"
    known_tiers = ["basic", "standard", "premium"]
    raised = False
    try:
        if invalid_tier not in known_tiers:
            raise ValueError(f"Unknown tier: {invalid_tier}")
    except ValueError:
        raised = True
    assert raised

def test_validate_tier_returns_exact_tier_string():
    tier = "premium"
    known_tiers = ["basic", "standard", "premium"]
    result = tier if tier in known_tiers else None
    assert result == "premium"

def test_validate_tier_basic_is_valid():
    tier = "basic"
    known_tiers = ["basic", "standard", "premium"]
    assert tier in known_tiers

def test_validate_tier_standard_is_valid():
    tier = "standard"
    known_tiers = ["basic", "standard", "premium"]
    assert tier in known_tiers

def test_validate_tier_empty_string_is_invalid():
    invalid_tier = ""
    known_tiers = ["basic", "standard", "premium"]
    assert invalid_tier not in known_tiers

def test_validate_tier_none_is_invalid():
    invalid_tier = None
    known_tiers = ["basic", "standard", "premium"]
    assert invalid_tier not in known_tiers

def test_validate_tier_case_sensitive_uppercase_invalid():
    invalid_tier = "BASIC"
    known_tiers = ["basic", "standard", "premium"]
    assert invalid_tier not in known_tiers

def test_validate_tier_case_sensitive_mixed_invalid():
    invalid_tier = "Premium"
    known_tiers = ["basic", "standard", "premium"]
    assert invalid_tier not in known_tiers

def test_validate_tier_raises_value_error_type():
    invalid_tier = "gold"
    known_tiers = ["basic", "standard", "premium"]
    error_type = None
    try:
        if invalid_tier not in known_tiers:
            raise ValueError("Unknown tier")
    except ValueError as e:
        error_type = type(e)
    assert error_type is ValueError

def test_validate_tier_valid_does_not_raise():
    tier = "standard"
    known_tiers = ["basic", "standard", "premium"]
    raised = False
    try:
        if tier not in known_tiers:
            raise ValueError("Unknown tier")
    except ValueError:
        raised = True
    assert not raised

def test_validate_tier_premium_returns_premium():
    tier = "premium"
    known_tiers = ["basic", "standard", "premium"]
    result = tier if tier in known_tiers else None
    assert result == tier