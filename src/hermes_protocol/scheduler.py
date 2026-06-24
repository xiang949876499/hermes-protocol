from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from enum import Enum
from typing import Any


class WorkerStatus(str, Enum):
    COMPLETED = "completed"
    FAILED = "failed"
    KILLED = "killed"
    RUNNING = "running"


class TaskType(str, Enum):
    RESEARCH = "research"
    CODE = "code"
    TEST = "test"
    GENERIC = "generic"


class ExecutionLane(str, Enum):
    FRESH = "fresh"
    FORK = "fork"
    TEAMMATE = "teammate"


@dataclass
class TaskPacket:
    task_id: str
    goal: str
    task_type: TaskType = TaskType.GENERIC
    risk: str = "normal"
    lane_hint: ExecutionLane | None = None
    teammate_id: str = ""
    verification_required: bool | None = None
    why: str = ""
    scope_in: list[str] = field(default_factory=list)
    scope_out: list[str] = field(default_factory=list)
    facts: list[str] = field(default_factory=list)
    open_questions: list[str] = field(default_factory=list)
    success_criteria: str = ""
    evidence_required: str = ""
    extra_context: dict[str, Any] = field(default_factory=dict)
    trace_id: str = ""
    span_id: str = ""
    parent_span_id: str = ""


class SchedulerProtocol(ABC):
    """Protocol-level scheduler contract."""

    @abstractmethod
    def run(self, task: TaskPacket) -> Any:
        """Run one task packet and return an implementation-specific result."""
