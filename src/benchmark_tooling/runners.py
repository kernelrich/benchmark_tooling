from __future__ import annotations

from .models import RunResult


def run_benchmark(scenario_name: str, agent_name: str) -> RunResult:
    """Execute a benchmark run and return the result.

    This is a stub implementation. Replace the body with real evaluation logic
    once agent adapters and scenario loaders are in place.
    """
    return RunResult(
        scenario=scenario_name,
        agent=agent_name,
        score=0.0,
        metrics={"status": 0.0},
    )
