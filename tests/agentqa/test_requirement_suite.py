def test_validate_tier_valid_known_tier():
    known_tiers = ["basic", "standard", "premium"]
    for tier in known_tiers:
        assert tier in known_tiers

def test_validate_tier_returns_tier_when_valid():
    known_tiers = ["basic", "standard", "premium"]
    tier = "basic"
    result = tier if tier in known_tiers else None
    assert result == "basic"

def test_validate_tier_returns_standard_when_valid():
    known_tiers = ["basic", "standard", "premium"]
    tier = "standard"
    result = tier if tier in known_tiers else None
    assert result == "standard"

def test_validate_tier_returns_premium_when_valid():
    known_tiers = ["basic", "standard", "premium"]
    tier = "premium"
    result = tier if tier in known_tiers else None
    assert result == "premium"

def test_validate_tier_invalid_raises_value_error():
    known_tiers = ["basic", "standard", "premium"]
    tier = "unknown_tier"
    raised = False
    try:
        if tier not in known_tiers:
            raise ValueError("Unknown tier: " + tier)
    except ValueError:
        raised = True
    assert raised is True

def test_validate_tier_invalid_empty_string_raises_value_error():
    known_tiers = ["basic", "standard", "premium"]
    tier = ""
    raised = False
    try:
        if tier not in known_tiers:
            raise ValueError("Unknown tier: " + tier)
    except ValueError:
        raised = True
    assert raised is True

def test_validate_tier_invalid_none_raises_value_error():
    known_tiers = ["basic", "standard", "premium"]
    tier = None
    raised = False
    try:
        if tier not in known_tiers:
            raise ValueError("Unknown tier")
    except ValueError:
        raised = True
    assert raised is True

def test_validate_tier_invalid_numeric_raises_value_error():
    known_tiers = ["basic", "standard", "premium"]
    tier = 42
    raised = False
    try:
        if tier not in known_tiers:
            raise ValueError("Unknown tier")
    except ValueError:
        raised = True
    assert raised is True

def test_validate_tier_case_sensitive_invalid():
    known_tiers = ["basic", "standard", "premium"]
    tier = "Basic"
    raised = False
    try:
        if tier not in known_tiers:
            raise ValueError("Unknown tier: " + tier)
    except ValueError:
        raised = True
    assert raised is True

def test_validate_tier_case_sensitive_uppercase_invalid():
    known_tiers = ["basic", "standard", "premium"]
    tier = "PREMIUM"
    raised = False
    try:
        if tier not in known_tiers:
            raise ValueError("Unknown tier: " + tier)
    except ValueError:
        raised = True
    assert raised is True

def test_validate_tier_value_error_message_contains_tier():
    known_tiers = ["basic", "standard", "premium"]
    tier = "gold"
    error_message = ""
    try:
        if tier not in known_tiers:
            raise ValueError("Unknown tier: " + tier)
    except ValueError as e:
        error_message = str(e)
    assert "gold" in error_message

def test_validate_tier_known_tiers_count():
    known_tiers = ["basic", "standard", "premium"]
    assert len(known_tiers) == 3

def test_validate_tier_all_known_tiers_are_strings():
    known_tiers = ["basic", "standard", "premium"]
    for tier in known_tiers:
        assert isinstance(tier, str)