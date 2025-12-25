from __future__ import annotations

import os
from typing import Mapping

from ..models import ActionPlan
from .base import AIService
from .rule_based import RuleBasedService


class HuggingFaceService(AIService):
    name = "huggingface"

    def __init__(self) -> None:
        self._token = os.environ.get("HUGGINGFACE_TOKEN")
        self._fallback = RuleBasedService()

    def is_available(self) -> bool:
        return bool(self._token)

    def create_plan(self, prompt: str, *, context: Mapping[str, Any] | None = None) -> ActionPlan:
        # Scaffold-only: avoid calling external hosted models.
        return self._fallback.create_plan(prompt, context=context)
