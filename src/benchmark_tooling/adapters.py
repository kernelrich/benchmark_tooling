from __future__ import annotations

from typing import Any, Protocol


class AgentAdapter(Protocol):
    """Interface that every agent adapter must satisfy."""

    def reset(self) -> None: ...

    def observe(self, observation: Any) -> None: ...

    def act(self) -> Any: ...


class BaseAgentAdapter:
    """Minimal base class providing no-op implementations of the adapter interface."""

    def __init__(self, config: dict[str, Any] | None = None) -> None:
        self.config: dict[str, Any] = config or {}

    def reset(self) -> None:
        return None

    def observe(self, observation: Any) -> None:  # noqa: ARG002
        return None

    def act(self) -> Any:
        return {"status": "not_implemented"}
