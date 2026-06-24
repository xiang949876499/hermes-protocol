from __future__ import annotations

from typing import Any, Protocol


class AgentHooks(Protocol):
    """Protocol-level runtime hook callbacks."""

    def emit(self, event: str, payload: dict[str, Any]) -> None:
        """Emit a runtime hook event."""
