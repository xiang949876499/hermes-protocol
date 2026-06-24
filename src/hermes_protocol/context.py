from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime
from typing import Any


@dataclass
class CompressedContent:
    """Result shape returned by context engines."""

    summary: str
    original_token_count: int = 0
    compressed_token_count: int = 0
    compression_ratio: float = 0.0
    metadata: dict[str, Any] = field(default_factory=dict)


class ContextEngine(ABC):
    """Protocol-level context engine contract."""

    @abstractmethod
    def compress(self, messages: list[dict[str, Any]]) -> CompressedContent:
        """Compress message history into a protocol-level summary."""

    @abstractmethod
    def get_system_prompt(self) -> str:
        """Return the active system prompt."""

    @abstractmethod
    def estimate_tokens(self, messages: list[dict[str, Any]]) -> int:
        """Estimate token count for protocol messages."""


@dataclass
class Message:
    role: str
    content: Any
    tool_calls: list[dict[str, Any]] | None = None
    tool_call_id: str | None = None
    trace_id: str = ""
    span_id: str = ""
    parent_span_id: str = ""
    timestamp: datetime = field(default_factory=datetime.now)


@dataclass
class WorkingMemory:
    session_id: str = ""
    session_root: str = ".agent"
    todo_path: str = ".agent/todo.md"
    summary_path: str = ".agent/session-memory.md"
    snapshot_path: str = ".agent/snapshots/"
    logs_dir: str = ".agent/logs"
    transcript_path: str = ".agent/transcript.jsonl"
    state_path: str = ".agent/state.json"
    scheduler_results_path: str = ".agent/scheduler-results.jsonl"
    tool_results_path: str = ".agent/tool-results/"
