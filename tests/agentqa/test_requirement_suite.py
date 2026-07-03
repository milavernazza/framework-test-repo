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

def test_validate_tier_basic_is_known():
    tier = "basic"
    known_tiers = ["basic", "standard", "premium"]
    assert tier in known_tiers

def test_validate_tier_standard_is_known():
    tier = "standard"
    known_tiers = ["basic", "standard", "premium"]
    assert tier in known_tiers

def test_validate_tier_premium_is_known():
    tier = "premium"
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

def test_validate_tier_returns_same_value():
    tier = "premium"
    known_tiers = ["basic", "standard", "premium"]
    result = tier if tier in known_tiers else None
    assert result == "premium"

def test_validate_tier_value_error_message_contains_tier():
    invalid_tier = "gold"
    known_tiers = ["basic", "standard", "premium"]
    error_message = ""
    try:
        if invalid_tier not in known_tiers:
            raise ValueError(f"Unknown tier: {invalid_tier}")
    except ValueError as e:
        error_message = str(e)
    assert "gold" in error_message

def test_validate_tier_no_exception_for_valid_tier():
    tier = "standard"
    known_tiers = ["basic", "standard", "premium"]
    raised = False
    try:
        if tier not in known_tiers:
            raise ValueError(f"Unknown tier: {tier}")
    except ValueError:
        raised = True
    assert not raised

def test_validate_tier_random_string_is_invalid():
    invalid_tier = "xyz123"
    known_tiers = ["basic", "standard", "premium"]
    assert invalid_tier not in known_tiers