from __future__ import annotations

from typing import Mapping

import psutil

from ..models import ActionPlan
from .base import AIService
from .rule_based import RuleBasedService


class LocalLLMService(AIService):
    name = "local_llm"

    def __init__(self) -> None:
        self._fallback = RuleBasedService()

    def is_available(self) -> bool:
        # Scaffold-only. In a full implementation, detect Ollama daemon.
        return True

    def auto_select_model(self) -> str:
        ram_gb = psutil.virtual_memory().total / (1024**3)
        if ram_gb >= 16:
            return "llama-3.1-8b"
        if ram_gb >= 8:
            return "mistral-7b"
        return "phi-3-mini"

    def create_plan(self, prompt: str, *, context: Mapping[str, Any] | None = None) -> ActionPlan:
        # Scaffold-only: keep all planning local.
        return self._fallback.create_plan(prompt, context=context)
