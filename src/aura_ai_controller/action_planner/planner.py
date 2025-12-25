from __future__ import annotations

from ..models import ActionPlan, Intent, PlanStep, PrivacyLevel


class ActionPlanner:
    """Converts an Intent into a sequence of executable steps."""

    def create_plan(self, intent: Intent) -> ActionPlan:
        if intent.primary_intent == "file_operation":
            return self._plan_file_operations(intent)

        if intent.primary_intent == "app_operation":
            target = str(intent.entities.get("target") or "")
            return ActionPlan(
                intent="open_application",
                privacy_level=PrivacyLevel.LOW,
                estimated_time="2 seconds",
                steps=(
                    PlanStep(
                        number=1,
                        action="open_application",
                        parameters={"name": target},
                        expected_result=f"Open {target}" if target else "Open an application",
                        safety_check="permission_open_applications",
                        requires_confirmation=False,
                        reversible=False,
                    ),
                ),
            )

        return ActionPlan(
            intent="noop",
            privacy_level=PrivacyLevel.LOW,
            estimated_time="0 seconds",
            steps=(
                PlanStep(
                    number=1,
                    action="explain_capabilities",
                    parameters={"message": "I couldn't determine an actionable intent."},
                    expected_result="Show help message",
                ),
            ),
        )

    def _plan_file_operations(self, intent: Intent) -> ActionPlan:
        location = str(intent.parameters.get("location", "~/Documents"))
        patterns = intent.parameters.get("patterns") or ["*"]
        sort_by = str(intent.parameters.get("sort_by", "date_modified"))

        steps: list[PlanStep] = [
            PlanStep(
                number=1,
                action="search_files",
                parameters={
                    "directory": location,
                    "patterns": patterns,
                    "recursive": True,
                },
                expected_result="Return matching files",
                safety_check="verify_directory_exists",
                requires_confirmation=False,
                reversible=False,
                timeout_s=30,
            ),
        ]

        if intent.secondary_intent == "search_and_organize":
            steps.append(
                PlanStep(
                    number=2,
                    action="sort_files",
                    parameters={
                        "files": "{{step1.results}}",
                        "by": sort_by,
                        "order": "descending",
                    },
                    expected_result=f"Sort files by {sort_by}",
                    requires_confirmation=True,
                    safety_check="confirm_results_count",
                    reversible=False,
                )
            )

        return ActionPlan(
            intent="file_operation",
            steps=tuple(steps),
            estimated_time="45 seconds",
            privacy_level=PrivacyLevel.LOW,
        )
