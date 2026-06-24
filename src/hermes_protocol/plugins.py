from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any


@dataclass
class PluginDescriptor:
    name: str
    version: str = "0.0.0"
    capabilities: list[str] = field(default_factory=list)
    metadata: dict[str, Any] = field(default_factory=dict)


class PluginProtocol(ABC):
    """Protocol-level plugin contract."""

    @abstractmethod
    def descriptor(self) -> PluginDescriptor:
        """Return plugin metadata."""
