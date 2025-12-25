from __future__ import annotations

import re
from typing import Any

from ..models import Intent


class IntentRecognition:
    """Multi-stage intent parsing scaffold with simple heuristics."""

    def parse_intent(self, user_input: str) -> Intent:
        text = user_input.strip()
        lowered = text.lower()

        entities: dict[str, Any] = {}
        params: dict[str, Any] = {}

        if any(w in lowered for w in ["find", "search", "locate"]):
            primary = "file_operation"
            secondary = "search"
            entities["action"] = "search_files"

            year = re.search(r"\b(19|20)\d{2}\b", lowered)
            if year:
                entities["timeframe"] = year.group(0)

            # crude extension detection
            exts = re.findall(r"\.(pdf|docx|txt|png|jpg|jpeg)\b", lowered)
            if exts:
                params["patterns"] = [f"*.{e}" for e in sorted(set(exts))]

            # default location
            params.setdefault("location", "~/Documents")

            if any(w in lowered for w in ["sort", "organize"]):
                secondary = "search_and_organize"
                entities["action"] = "find_and_sort"
                params.setdefault("sort_by", "date_modified")

            return Intent(
                primary_intent=primary,
                secondary_intent=secondary,
                confidence=0.7,
                entities=entities,
                parameters=params,
                safety_level="low_risk",
                required_permissions=("read_files",),
            )

        if any(w in lowered for w in ["open", "launch", "start"]):
            primary = "app_operation"
            entities["action"] = "open_app"
            m = re.search(r"(?:open|launch|start)\s+(.+)$", text, re.IGNORECASE)
            if m:
                entities["target"] = m.group(1).strip()
            return Intent(
                primary_intent=primary,
                secondary_intent=None,
                confidence=0.65,
                entities=entities,
                parameters={},
                safety_level="low_risk",
                required_permissions=("open_applications",),
            )

        return Intent(
            primary_intent="unknown",
            secondary_intent=None,
            confidence=0.2,
            entities={"raw": text},
            parameters={},
            safety_level="low_risk",
            required_permissions=(),
        )
