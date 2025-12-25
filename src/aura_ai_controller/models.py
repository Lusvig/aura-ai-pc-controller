from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Mapping, Sequence


class PrivacyLevel(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


@dataclass(frozen=True)
class Intent:
    primary_intent: str
    secondary_intent: str | None = None
    confidence: float = 0.0
    entities: Mapping[str, Any] = field(default_factory=dict)
    parameters: Mapping[str, Any] = field(default_factory=dict)
    safety_level: str = "low_risk"
    required_permissions: Sequence[str] = ()


@dataclass(frozen=True)
class PlanStep:
    number: int
    action: str
    parameters: Mapping[str, Any] = field(default_factory=dict)
    expected_result: str | None = None
    safety_check: str | None = None
    requires_confirmation: bool = False
    reversible: bool = False
    timeout_s: int | None = None


@dataclass(frozen=True)
class ActionPlan:
    intent: str
    steps: Sequence[PlanStep]
    estimated_time: str = "unknown"
    privacy_level: PrivacyLevel = PrivacyLevel.LOW


@dataclass(frozen=True)
class StepResult:
    number: int
    action: str
    success: bool
    output: Any = None
    error: str | None = None


@dataclass(frozen=True)
class ExecutionResult:
    success: bool
    cancelled: bool = False
    steps: Sequence[StepResult] = ()
    rollback_data: Sequence[Mapping[str, Any]] = ()


@dataclass(frozen=True)
class SafetyDecision:
    allowed: bool
    requires_confirmation: bool
    reason: str
    confirmation_level: str | None = None
