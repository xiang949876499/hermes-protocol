from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Protocol


@dataclass(frozen=True)
class ControlLocator:
    automation_id: str = ""
    control_type: str = ""
    name: str = ""
    parent_path: str = ""
    x: int = 0
    y: int = 0


@dataclass
class ComputerAction:
    action_id: str = ""
    task_id: str = ""
    action_type: str = ""
    target_app: str = ""
    target_window: str = ""
    params: dict[str, Any] = field(default_factory=dict)
    control: ControlLocator | None = None


@dataclass
class ComputerPlan:
    task_id: str = ""
    goal: str = ""
    target_apps: list[str] = field(default_factory=list)
    actions: list[ComputerAction] = field(default_factory=list)
    estimated_files: list[str] = field(default_factory=list)


@dataclass
class ComputerApproval:
    approval_id: str = ""
    task_id: str = ""
    mode: str = "tiered"
    allowed_apps: list[str] = field(default_factory=list)
    allowed_actions: list[str] = field(default_factory=list)
    expires_at: float = 0.0


class ComputerRuntime(Protocol):
    """Protocol-level computer operation runtime."""

    def plan(self, goal: str) -> ComputerPlan:
        """Build a computer operation plan."""

    def execute(self, action: ComputerAction, approval: ComputerApproval) -> Any:
        """Execute one approved computer action."""
