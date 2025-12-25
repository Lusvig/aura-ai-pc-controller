from __future__ import annotations

import subprocess
from dataclasses import dataclass
from typing import Sequence

import psutil


@dataclass(frozen=True)
class ProcessInfo:
    pid: int
    name: str
    memory_rss: int


class ProcessManager:
    def list_processes(self, *, limit: int = 50, sort_by: str = "memory") -> list[ProcessInfo]:
        procs: list[ProcessInfo] = []
        for p in psutil.process_iter(attrs=["pid", "name", "memory_info"]):
            try:
                mem = int(p.info["memory_info"].rss) if p.info.get("memory_info") else 0
                procs.append(ProcessInfo(pid=int(p.info["pid"]), name=str(p.info.get("name") or ""), memory_rss=mem))
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue

        if sort_by == "memory":
            procs.sort(key=lambda x: x.memory_rss, reverse=True)
        else:
            procs.sort(key=lambda x: x.name.lower())
        return procs[:limit]

    def start_process(self, argv: Sequence[str]) -> subprocess.Popen[str]:
        return subprocess.Popen(list(argv), text=True)
