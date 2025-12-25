from __future__ import annotations

from dataclasses import dataclass
from typing import Mapping


@dataclass(frozen=True)
class PermissionLevel:
    name: str
    permissions: tuple[str, ...]


class PermissionManager:
    """In-memory permission system scaffold.

    A UI-backed permission dialog is intentionally not implemented here.
    Consumers should implement their own interactive confirmation flow.
    """

    PERMISSION_LEVELS: Mapping[str, PermissionLevel] = {
        "level_1": PermissionLevel(
            name="Basic Operations",
            permissions=(
                "open_applications",
                "search_web",
                "read_public_files",
                "create_documents",
            ),
        ),
        "level_2": PermissionLevel(
            name="File Management",
            permissions=(
                "modify_user_files",
                "organize_folders",
                "delete_user_files",
                "install_user_apps",
            ),
        ),
        "level_3": PermissionLevel(
            name="System Operations",
            permissions=(
                "modify_system_settings",
                "manage_processes",
                "access_system_logs",
                "change_network_settings",
            ),
        ),
        "level_4": PermissionLevel(
            name="Administrative",
            permissions=(
                "elevated_commands",
                "registry_edits",
                "service_management",
                "driver_installation",
            ),
        ),
    }

    def __init__(self, granted: tuple[str, ...] = ("level_1",)) -> None:
        self._granted_levels: set[str] = set(granted)

    def grant_level(self, level: str) -> None:
        if level not in self.PERMISSION_LEVELS:
            raise ValueError(f"Unknown permission level: {level}")
        self._granted_levels.add(level)

    def has_permission(self, permission: str) -> bool:
        for level in self._granted_levels:
            if permission in self.PERMISSION_LEVELS[level].permissions:
                return True
        return False

    def require(self, permission: str) -> None:
        if not self.has_permission(permission):
            raise PermissionError(
                f"Permission not granted: {permission}. "
                "Interactive permission flow not implemented in scaffold."
            )
