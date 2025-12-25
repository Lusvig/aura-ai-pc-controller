from __future__ import annotations

from typing import Any, Mapping


class ResponseVisualizer:
    def display_action_plan(self, plan: Mapping[str, Any]) -> Mapping[str, Any]:
        # Scaffold: return a normalized visualization structure that UIs can render.
        steps = plan.get("steps", [])
        return {
            "type": "action_flow",
            "nodes": [
                {
                    "id": f"step_{i + 1}",
                    "action": step.get("action"),
                    "parameters": step.get("parameters", {}),
                    "status": "pending",
                }
                for i, step in enumerate(steps)
            ],
            "edges": [],
        }
