from __future__ import annotations

import time
from dataclasses import dataclass
from typing import Any


@dataclass
class CacheEntry:
    value: Any
    expires_at: float


class CacheManager:
    """Simple TTL cache scaffold.

    A full implementation would provide multi-level (memory/disk/persistent)
    caching; this keeps the interface and basic behavior.
    """

    def __init__(self) -> None:
        self._memory: dict[str, CacheEntry] = {}

    def get(self, key: str) -> Any | None:
        entry = self._memory.get(key)
        if not entry:
            return None
        if time.time() >= entry.expires_at:
            self._memory.pop(key, None)
            return None
        return entry.value

    def set(self, key: str, value: Any, *, ttl_s: int = 300) -> None:
        self._memory[key] = CacheEntry(value=value, expires_at=time.time() + ttl_s)

    def clear(self) -> None:
        self._memory.clear()
