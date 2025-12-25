from aura_ai_controller.intent_engine.intent_recognition import IntentRecognition


def test_intent_search_and_sort() -> None:
    engine = IntentRecognition()
    intent = engine.parse_intent("Find and sort tax documents 2023 as PDF")

    assert intent.primary_intent == "file_operation"
    assert intent.secondary_intent == "search_and_organize"
    assert intent.entities.get("timeframe") == "2023"
    assert "*.pdf" in (intent.parameters.get("patterns") or [])
