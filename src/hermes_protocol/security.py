from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any


@dataclass
class PolicyDecision:
    allowed: bool
    reason: str = ""
    risk: str = "low"
    metadata: dict[str, Any] = field(default_factory=dict)


class ApprovalGate(ABC):
    """Protocol-level approval gate contract."""

    @abstractmethod
    def approve(self, item_id: str, reviewer: str) -> bool:
        """Approve a staged item."""

    @abstractmethod
    def reject(self, item_id: str, reviewer: str, reason: str) -> bool:
        """Reject a staged item."""


class PolicyRule(ABC):
    """Protocol-level policy rule contract."""

    @abstractmethod
    def evaluate(self, payload: dict[str, Any]) -> PolicyDecision:
        """Evaluate a payload and return a policy decision."""
