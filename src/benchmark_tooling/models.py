from dataclasses import dataclass, field
from typing import Any


@dataclass(slots=True)
class AgentSpec:
    """Describes an agent to be evaluated."""

    name: str
    kind: str
    config: dict[str, Any] = field(default_factory=dict)


@dataclass(slots=True)
class ScenarioSpec:
    """Describes a benchmark scenario."""

    name: str
    dataset: str
    metrics: list[str] = field(default_factory=list)
    description: str = ""


@dataclass(slots=True)
class RunResult:
    """Holds the result of a single benchmark run."""

    scenario: str
    agent: str
    score: float
    metrics: dict[str, float] = field(default_factory=dict)
