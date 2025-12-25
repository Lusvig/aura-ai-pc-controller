from __future__ import annotations

import os
from typing import Mapping

from ..models import ActionPlan
from .base import AIService
from .rule_based import RuleBasedService


class GeminiService(AIService):
    name = "gemini"

    def __init__(self) -> None:
        self._api_key = os.environ.get("GEMINI_API_KEY")
        self._fallback = RuleBasedService()

    def is_available(self) -> bool:
        return bool(self._api_key)

    def create_plan(self, prompt: str, *, context: Mapping[str, Any] | None = None) -> ActionPlan:
        # Scaffold-only: avoid making network calls in core library.
        # A full implementation would call google-generativeai and parse JSON.
        return self._fallback.create_plan(prompt, context=context)
