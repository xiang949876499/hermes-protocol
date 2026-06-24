from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any


class ToolRuntime(ABC):
    """Protocol-level tool runtime contract."""

    @abstractmethod
    def list_tools(self) -> list[dict[str, Any]]:
        """Return tool descriptors."""

    @abstractmethod
    def execute(self, name: str, arguments: dict[str, Any]) -> Any:
        """Execute a named tool with JSON-like arguments."""
