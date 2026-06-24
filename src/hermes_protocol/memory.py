from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any


class MemoryStore(ABC):
    """Protocol-level memory store contract."""

    @abstractmethod
    def get(self, key: str) -> Any:
        """Return a value by key."""

    @abstractmethod
    def set(self, key: str, value: Any) -> None:
        """Store a value by key."""
