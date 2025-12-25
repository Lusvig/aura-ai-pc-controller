from __future__ import annotations

from typing import Any, Mapping

from ..action_planner.planner import ActionPlanner
from ..intent_engine.intent_recognition import IntentRecognition
from ..models import ActionPlan
from .base import AIService


class RuleBasedService(AIService):
    name = "rule_based"

    def __init__(self) -> None:
        self._intent = IntentRecognition()
        self._planner = ActionPlanner()

    def is_available(self) -> bool:
        return True

    def create_plan(self, prompt: str, *, context: Mapping[str, Any] | None = None) -> ActionPlan:
        intent = self._intent.parse_intent(prompt)
        return self._planner.create_plan(intent)
