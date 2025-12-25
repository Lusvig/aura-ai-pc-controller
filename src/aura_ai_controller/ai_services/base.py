from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping, Protocol

from ..models import ActionPlan


@dataclass(frozen=True)
class AIServiceError(Exception):
    message: str

    def __str__(self) -> str:  # pragma: no cover
        return self.message


class AIService(Protocol):
    name: str

    def is_available(self) -> bool:
        ...

    def create_plan(self, prompt: str, *, context: Mapping[str, Any] | None = None) -> ActionPlan:
        ...
