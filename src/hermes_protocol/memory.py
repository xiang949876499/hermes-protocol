from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any


class MemoryStore(ABC):
    """Protocol-level memory store contract."""

    @abstractmethod
    def store(self, key: str, value: str) -> None:
        """Store a string value by key."""

    @abstractmethod
    def retrieve(self, key: str) -> str | None:
        """Retrieve a string value by key."""

    @abstractmethod
    def search(self, query: str, limit: int = 10) -> list[dict[str, Any]]:
        """Search stored memories."""

    @abstractmethod
    def delete(self, key: str) -> bool:
        """Delete one stored memory by key."""

    @abstractmethod
    def list_keys(self) -> list[str]:
        """List stored memory keys."""

    def get(self, key: str) -> str | None:
        """Compatibility alias for key-value stores."""
        return self.retrieve(key)

    def set(self, key: str, value: str) -> None:
        """Compatibility alias for key-value stores."""
        self.store(key, value)
