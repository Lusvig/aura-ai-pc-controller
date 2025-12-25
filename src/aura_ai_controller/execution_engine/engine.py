from __future__ import annotations

import os
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Mapping

from ..models import ActionPlan, ExecutionResult, PlanStep, StepResult
from ..security.permission_system import PermissionManager
from ..security.safety_system import SafetySystem
from ..utils.audit_logger import AuditLogger


@dataclass(frozen=True)
class ExecutionOptions:
    dry_run: bool = True


class ExecutionEngine:
    """Executes an ActionPlan with safety checks.

    The scaffold supports a small set of safe, local-only actions.
    """

    def __init__(
        self,
        *,
        safety: SafetySystem | None = None,
        permissions: PermissionManager | None = None,
        audit: AuditLogger | None = None,
        options: ExecutionOptions | None = None,
    ) -> None:
        self._safety = safety or SafetySystem()
        self._permissions = permissions or PermissionManager()
        self._audit = audit or AuditLogger()
        self._options = options or ExecutionOptions()

    def execute_plan(self, plan: ActionPlan) -> ExecutionResult:
        results: list[StepResult] = []
        rollback_stack: list[Mapping[str, Any]] = []

        self._audit.log(
            "plan_start",
            details={
                "intent": plan.intent,
                "steps": [s.action for s in plan.steps],
                "dry_run": self._options.dry_run,
            },
        )

        for step in plan.steps:
            try:
                self._audit.log("step_start", details={"step": step.number, "action": step.action})
                output = self._execute_step(step)
                results.append(
                    StepResult(
                        number=step.number,
                        action=step.action,
                        success=True,
                        output=output,
                    )
                )
            except Exception as e:  # noqa: BLE001
                self._audit.log(
                    "step_error",
                    details={
                        "step": step.number,
                        "action": step.action,
                        "error": str(e),
                    },
                )
                results.append(
                    StepResult(
                        number=step.number,
                        action=step.action,
                        success=False,
                        error=str(e),
                    )
                )
                return ExecutionResult(success=False, steps=tuple(results), rollback_data=tuple(rollback_stack))

        self._audit.log("plan_complete", details={"success": True})
        return ExecutionResult(success=True, steps=tuple(results), rollback_data=tuple(rollback_stack))

    def _execute_step(self, step: PlanStep) -> Any:
        if step.action == "explain_capabilities":
            return step.parameters.get("message")

        if step.action == "search_files":
            return self._search_files(step.parameters)

        if step.action == "sort_files":
            return self._sort_files(step.parameters)

        if step.action == "open_application":
            self._permissions.require("open_applications")
            if self._options.dry_run:
                return {"dry_run": True, "opened": step.parameters.get("name")}
            raise NotImplementedError("Real application launching is not implemented in scaffold")

        raise ValueError(f"Unknown action: {step.action}")

    def _search_files(self, params: Mapping[str, Any]) -> list[str]:
        directory = os.path.expanduser(str(params.get("directory", "~/Documents")))
        patterns = params.get("patterns") or ["*"]
        recursive = bool(params.get("recursive", True))

        path = Path(directory)
        if not path.exists() or not path.is_dir():
            raise FileNotFoundError(f"Directory not found: {path}")

        matches: list[Path] = []
        for pat in patterns:
            glob_pat = f"**/{pat}" if recursive else pat
            matches.extend(path.glob(glob_pat))

        files = [p for p in matches if p.is_file()]
        # de-dup while preserving a stable order
        unique: dict[str, Path] = {str(p.resolve()): p for p in files}
        return list(unique.keys())

    def _sort_files(self, params: Mapping[str, Any]) -> list[str]:
        # The planner uses a templated placeholder for files; in a real engine we
        # would resolve it from previous step results. In this scaffold, accept a
        # list or return a no-op when unresolved.
        files_param = params.get("files")
        if isinstance(files_param, list):
            files = [Path(f) for f in files_param]
        else:
            return []

        by = str(params.get("by", "date_modified"))
        reverse = str(params.get("order", "descending")).lower().startswith("desc")

        if by == "date_modified":
            files_sorted = sorted(files, key=lambda p: p.stat().st_mtime, reverse=reverse)
        else:
            files_sorted = sorted(files, key=lambda p: p.name.lower(), reverse=reverse)

        return [str(p) for p in files_sorted]
