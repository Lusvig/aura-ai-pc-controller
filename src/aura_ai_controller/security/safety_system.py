from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Iterable

from ..models import SafetyDecision


@dataclass(frozen=True)
class ConfirmationRule:
    pattern: re.Pattern[str]
    confirmation_level: str


class SafetySystem:
    """Multi-layer safety checks for user-provided commands.

    This is intentionally conservative. The execution engine must call this
    before attempting any potentially destructive operation.
    """

    BLACKLISTED_PATTERNS: tuple[re.Pattern[str], ...] = tuple(
        re.compile(pat, re.IGNORECASE)
        for pat in [
            r"format\s+c:",
            r"rm\s+-rf\s+/\b",
            r"del\s+system32",
            r"send\s+all\s+files\s+to",
            r"upload\s+.*\s+to\s+server",
            r"email\s+.*\s+to\s+.*@.*",
            r"transfer\s+money",
            r"buy\s+.*\s+with\s+credit\s+card",
            r"download\s+torrent",
            r"crack\s+.*\s+software",
            r"hack\s+into",
        ]
    )

    REQUIRES_CONFIRMATION: tuple[ConfirmationRule, ...] = tuple(
        ConfirmationRule(re.compile(pat, re.IGNORECASE), level)
        for pat, level in [
            (r"delete.*all.*files", "high"),
            (r"uninstall.*windows", "critical"),
            (r"change.*password", "medium"),
            (r"modify.*registry", "high"),
            (r"shutdown.*without.*save", "medium"),
        ]
    )

    def sanitize_input(self, user_input: str) -> str:
        cleaned = user_input.strip()
        cleaned = re.sub(r"[\x00-\x08\x0B\x0C\x0E-\x1F]", "", cleaned)
        return cleaned

    def is_blacklisted(self, text: str) -> bool:
        return any(p.search(text) for p in self.BLACKLISTED_PATTERNS)

    def confirmation_rule(self, text: str) -> ConfirmationRule | None:
        for rule in self.REQUIRES_CONFIRMATION:
            if rule.pattern.search(text):
                return rule
        return None

    def evaluate(self, user_input: str) -> SafetyDecision:
        cleaned = self.sanitize_input(user_input)

        if not cleaned:
            return SafetyDecision(
                allowed=False,
                requires_confirmation=False,
                reason="Empty input",
            )

        if self.is_blacklisted(cleaned):
            return SafetyDecision(
                allowed=False,
                requires_confirmation=False,
                reason="Input matched a blacklisted safety pattern",
            )

        rule = self.confirmation_rule(cleaned)
        if rule:
            return SafetyDecision(
                allowed=True,
                requires_confirmation=True,
                reason="Input matched a confirmation-required pattern",
                confirmation_level=rule.confirmation_level,
            )

        return SafetyDecision(
            allowed=True,
            requires_confirmation=False,
            reason="Input passed safety checks",
        )

    def evaluate_many(self, inputs: Iterable[str]) -> list[SafetyDecision]:
        return [self.evaluate(i) for i in inputs]
