from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping

from ..ai_services.gemini_integration import GeminiService
from ..ai_services.huggingface_integration import HuggingFaceService
from ..ai_services.local_llm import LocalLLMService
from ..ai_services.rule_based import RuleBasedService
from ..models import ActionPlan, PrivacyLevel


@dataclass(frozen=True)
class ServiceSelection:
    service_name: str
    reason: str


class AIOrchestrator:
    """Selects an AI service based on safety/privacy requirements.

    The scaffold implements the selection matrix and always falls back to a
    local rule-based implementation to ensure offline functionality.
    """

    SERVICE_HIERARCHY: Mapping[str, list[str]] = {
        "critical_system": ["local_llm", "rule_based"],
        "privacy_sensitive": ["local_llm", "gemini", "huggingface"],
        "creative_tasks": ["gemini", "huggingface", "local_llm"],
        "code_generation": ["gemini", "huggingface", "local_llm"],
        "web_search": ["rule_based"],
        "image_analysis": ["rule_based"],
        "audio_processing": ["rule_based"],
    }

    def __init__(self) -> None:
        self._services = {
            "rule_based": RuleBasedService(),
            "local_llm": LocalLLMService(),
            "gemini": GeminiService(),
            "huggingface": HuggingFaceService(),
        }

    def select_service(
        self,
        task_type: str,
        privacy_level: PrivacyLevel,
        complexity: str = "low",
    ) -> ServiceSelection:
        # Privacy guardrails: when privacy is HIGH, never select cloud services.
        if privacy_level == PrivacyLevel.HIGH:
            for name in ["local_llm", "rule_based"]:
                svc = self._services.get(name)
                if svc and svc.is_available():
                    return ServiceSelection(name, "privacy_level=high")

        candidates = self.SERVICE_HIERARCHY.get(task_type, ["rule_based"])
        for name in candidates:
            svc = self._services.get(name)
            if svc and svc.is_available():
                return ServiceSelection(name, f"task_type={task_type}")

        return ServiceSelection("rule_based", "fallback")

    def create_plan(
        self,
        prompt: str,
        *,
        task_type: str = "privacy_sensitive",
        privacy_level: PrivacyLevel = PrivacyLevel.LOW,
        complexity: str = "low",
        context: Mapping[str, Any] | None = None,
    ) -> ActionPlan:
        selection = self.select_service(task_type, privacy_level, complexity)
        service = self._services[selection.service_name]
        return service.create_plan(prompt, context=context)
