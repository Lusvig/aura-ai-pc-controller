from __future__ import annotations

import json
import logging
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Mapping

from .app_paths import get_app_data_dir


@dataclass(frozen=True)
class AuditEvent:
    ts: str
    event: str
    details: Mapping[str, Any]


class AuditLogger:
    def __init__(self, log_dir: Path | None = None) -> None:
        self._dir = log_dir or get_app_data_dir()
        self._dir.mkdir(parents=True, exist_ok=True)
        self._path = self._dir / "audit.log.jsonl"

        self._logger = logging.getLogger("aura.audit")
        self._logger.setLevel(logging.INFO)

    @property
    def path(self) -> Path:
        return self._path

    def log(self, event: str, *, details: Mapping[str, Any] | None = None) -> None:
        payload = AuditEvent(
            ts=datetime.now(timezone.utc).isoformat(),
            event=event,
            details=details or {},
        )

        with self._path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(asdict(payload), ensure_ascii=False) + "\n")

        self._logger.info("%s", payload)
