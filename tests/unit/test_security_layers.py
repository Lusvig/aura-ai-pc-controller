from aura_ai_controller.security.safety_system import SafetySystem


def test_blacklisted_patterns_block() -> None:
    safety = SafetySystem()
    decision = safety.evaluate("rm -rf /")
    assert decision.allowed is False


def test_confirmation_required() -> None:
    safety = SafetySystem()
    decision = safety.evaluate("delete all files in my documents")
    assert decision.allowed is True
    assert decision.requires_confirmation is True
    assert decision.confirmation_level == "high"


def test_clean_input_allowed() -> None:
    safety = SafetySystem()
    decision = safety.evaluate("find my tax documents from 2023")
    assert decision.allowed is True
    assert decision.requires_confirmation is False
