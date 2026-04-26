from __future__ import annotations


def compute_exact_match(prediction: str, target: str) -> float:
    """Return 1.0 if prediction exactly matches target (after stripping whitespace)."""
    return 1.0 if prediction.strip() == target.strip() else 0.0


def aggregate_scores(scores: list[float]) -> float:
    """Return the mean of a list of scores, or 0.0 for an empty list."""
    if not scores:
        return 0.0
    return sum(scores) / len(scores)
