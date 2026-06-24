from __future__ import annotations

from abc import ABC, abstractmethod

from hermes_protocol.context import Message


class CompressorProtocol(ABC):
    """Protocol-level compression contract."""

    @abstractmethod
    def auto_compress(
        self,
        messages: list[Message],
        token_count: int,
        soft_limit: int,
    ) -> list[Message]:
        """Return messages after optional compression."""

    @abstractmethod
    def offload_tool_output(self, message: Message) -> Message:
        """Replace large tool output with a retrievable reference."""
