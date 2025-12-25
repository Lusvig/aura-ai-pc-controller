from __future__ import annotations

import argparse
import json
import sys
from typing import Any

from .ai_orchestrator.orchestrator import AIOrchestrator
from .execution_engine.engine import ExecutionEngine, ExecutionOptions
from .models import PrivacyLevel
from .security.safety_system import SafetySystem
from .ui.main_window import MainWindow


def _print_plan(plan: Any) -> None:
    payload = {
        "intent": plan.intent,
        "estimated_time": plan.estimated_time,
        "privacy_level": plan.privacy_level.value,
        "steps": [
            {
                "number": s.number,
                "action": s.action,
                "parameters": dict(s.parameters),
                "requires_confirmation": s.requires_confirmation,
            }
            for s in plan.steps
        ],
    }
    print(json.dumps(payload, indent=2))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="aura-ai", description="Aura AI Controller (alpha scaffold)")
    parser.add_argument("prompt", nargs="?", help="User prompt to plan/execute")
    parser.add_argument("--gui", action="store_true", help="Launch GUI (optional dependency)")
    parser.add_argument("--task-type", default="privacy_sensitive")
    parser.add_argument("--privacy", default="low", choices=["low", "medium", "high"])
    parser.add_argument("--dry-run", action="store_true", default=True)
    parser.add_argument("--execute", action="store_true", help="Execute the plan (still defaults to dry-run)")
    parser.add_argument(
        "--yes",
        action="store_true",
        help="Automatically approve confirmation-required steps (dangerous)",
    )

    args = parser.parse_args(argv)

    if args.gui:
        MainWindow().run()
        return 0

    prompt = args.prompt
    if not prompt:
        prompt = input("Aura> ").strip()

    safety = SafetySystem()
    decision = safety.evaluate(prompt)
    if not decision.allowed:
        print(f"Blocked: {decision.reason}", file=sys.stderr)
        return 2

    orchestrator = AIOrchestrator()
    plan = orchestrator.create_plan(
        prompt,
        task_type=args.task_type,
        privacy_level=PrivacyLevel(args.privacy),
    )

    _print_plan(plan)

    if not args.execute:
        return 0

    if any(s.requires_confirmation for s in plan.steps) and not args.yes:
        print(
            "Plan contains steps that require confirmation. Re-run with --yes to execute.",
            file=sys.stderr,
        )
        return 3

    engine = ExecutionEngine(options=ExecutionOptions(dry_run=args.dry_run))
    result = engine.execute_plan(plan)
    if not result.success:
        print("Execution failed", file=sys.stderr)
        for step in result.steps:
            if not step.success:
                print(f"- Step {step.number} {step.action}: {step.error}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
