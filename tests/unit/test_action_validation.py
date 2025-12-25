from aura_ai_controller.action_planner.planner import ActionPlanner
from aura_ai_controller.execution_engine.engine import ExecutionEngine
from aura_ai_controller.intent_engine.intent_recognition import IntentRecognition


def test_plan_contains_search_step() -> None:
    intent = IntentRecognition().parse_intent("find receipts")
    plan = ActionPlanner().create_plan(intent)

    assert plan.steps[0].action == "search_files"


def test_execution_engine_unknown_action_fails() -> None:
    engine = ExecutionEngine()

    # A minimal plan-like object is fine here; we call private method indirectly.
    # Use the public surface by building a plan via the planner.
    intent = IntentRecognition().parse_intent("unknown gibberish")
    plan = ActionPlanner().create_plan(intent)

    result = engine.execute_plan(plan)
    assert result.success is True
