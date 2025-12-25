from aura_ai_controller.ai_orchestrator.orchestrator import AIOrchestrator
from aura_ai_controller.models import PrivacyLevel


def test_orchestrator_falls_back_offline() -> None:
    orch = AIOrchestrator()
    plan = orch.create_plan(
        "find and sort tax documents 2023",
        task_type="privacy_sensitive",
        privacy_level=PrivacyLevel.HIGH,
    )

    assert plan.steps
    assert plan.intent == "file_operation"
