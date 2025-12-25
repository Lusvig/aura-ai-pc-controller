from __future__ import annotations

from dataclasses import dataclass

import psutil


@dataclass(frozen=True)
class SystemLoad:
    cpu_percent: float
    memory_available_mb: float


class ResourceMonitor:
    def get_system_load(self) -> SystemLoad:
        cpu = psutil.cpu_percent(interval=0.1)
        mem = psutil.virtual_memory()
        return SystemLoad(cpu_percent=cpu, memory_available_mb=mem.available / (1024 * 1024))

    def optimize_performance(self) -> dict[str, object]:
        load = self.get_system_load()
        if load.cpu_percent > 80:
            parallel_tasks = 1
        else:
            parallel_tasks = 4

        return {
            "parallel_tasks": parallel_tasks,
            "cpu_percent": load.cpu_percent,
            "memory_available_mb": load.memory_available_mb,
        }
