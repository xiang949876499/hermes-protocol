from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class GatewayEnvelope:
    type: str
    command: str
    payload: dict[str, Any] = field(default_factory=dict)
    id: str = ""
    protocol_version: str = "1.1"
    request_id: str = ""
    trace_id: str = ""
    status: str = "ok"
    result: dict[str, Any] | None = None
    error: dict[str, Any] | None = None


@dataclass
class GatewayCommand:
    name: str
    payload_schema: dict[str, Any] = field(default_factory=dict)
    requires_approval: bool = False


@dataclass
class GatewayEvent:
    event_type: str
    payload: dict[str, Any] = field(default_factory=dict)
    cursor: int = 0
    run_id: str = ""
    session_id: str = ""


@dataclass
class CapabilityDescriptor:
    name: str
    read_only: bool = True
    requires_approval: bool = False
    available: bool = True
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass
class DiscoveryPayloadModel:
    toolsets: list[str] = field(default_factory=list)
    capabilities: list[CapabilityDescriptor] = field(default_factory=list)
    scheduler_available: bool = False
    protocol_version: str = "1.1"
    supported_versions: list[str] = field(default_factory=list)
