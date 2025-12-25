from __future__ import annotations

import subprocess
from dataclasses import dataclass


@dataclass(frozen=True)
class AppleScriptResult:
    returncode: int
    stdout: str
    stderr: str


class AppleScriptEngine:
    def run(self, script: str, *, timeout_s: int = 30) -> AppleScriptResult:
        p = subprocess.run(
            ["osascript", "-e", script],
            capture_output=True,
            text=True,
            timeout=timeout_s,
        )
        return AppleScriptResult(returncode=p.returncode, stdout=p.stdout, stderr=p.stderr)
