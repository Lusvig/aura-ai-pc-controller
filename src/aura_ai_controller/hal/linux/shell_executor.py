from __future__ import annotations

import subprocess
from dataclasses import dataclass


@dataclass(frozen=True)
class ShellResult:
    returncode: int
    stdout: str
    stderr: str


class ShellExecutor:
    def run(self, command: str, *, timeout_s: int = 30) -> ShellResult:
        p = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True,
            timeout=timeout_s,
        )
        return ShellResult(returncode=p.returncode, stdout=p.stdout, stderr=p.stderr)
