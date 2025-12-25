from __future__ import annotations

import subprocess
from dataclasses import dataclass


@dataclass(frozen=True)
class PowerShellResult:
    returncode: int
    stdout: str
    stderr: str


class PowerShellBridge:
    def run(self, script: str, *, timeout_s: int = 30) -> PowerShellResult:
        p = subprocess.run(
            ["powershell", "-NoProfile", "-NonInteractive", "-Command", script],
            capture_output=True,
            text=True,
            timeout=timeout_s,
        )
        return PowerShellResult(returncode=p.returncode, stdout=p.stdout, stderr=p.stderr)
