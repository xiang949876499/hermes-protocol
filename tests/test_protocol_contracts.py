import importlib
import sys


def test_protocol_package_exports_without_runtime_imports():
    before = {name for name in sys.modules if name == "src" or name.startswith("src.")}

    protocol = importlib.import_module("hermes_protocol")

    assert protocol.ContextEngine
    assert protocol.CompressorProtocol
    assert protocol.SchedulerProtocol
    assert protocol.ToolRuntime
    assert protocol.ApprovalGate
    assert protocol.PolicyRule
    assert protocol.ComputerRuntime
    assert protocol.MemoryStore

    loaded_runtime_modules = {
        name
        for name in sys.modules
        if (name == "src" or name.startswith("src.")) and name not in before
    }
    assert loaded_runtime_modules == set()


def test_gateway_module_does_not_generate_discovery_payloads():
    gateway = importlib.import_module("hermes_protocol.gateway")

    assert hasattr(gateway, "DiscoveryPayloadModel")
    assert not hasattr(gateway, "discovery_payload")
    assert not hasattr(gateway, "build_discovery_payload")


def test_memory_store_declares_key_value_contract():
    from hermes_protocol import MemoryStore

    for method_name in ["store", "retrieve", "search", "delete", "list_keys", "get", "set"]:
        assert hasattr(MemoryStore, method_name)
