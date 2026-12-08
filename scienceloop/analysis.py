"""Publication-safe analysis helpers for ScienceLoop evaluations."""
from __future__ import annotations

from dataclasses import dataclass
from math import isfinite
from typing import Iterable, Sequence


@dataclass(frozen=True)
class Run:
    world_id: str
    policy: str
    budget: float
    spent: float
    correct: int
    incorrect: int
    probabilities: tuple[float, ...] = ()
    truths: tuple[int, ...] = ()

    def __post_init__(self) -> None:
        values = (self.budget, self.spent)
        if not all(isfinite(x) and x >= 0 for x in values):
            raise ValueError("budget and spent must be finite and non-negative")
        if self.spent > self.budget:
            raise ValueError("spent exceeds budget")
        if self.correct < 0 or self.incorrect < 0:
            raise ValueError("declaration counts must be non-negative")
        if len(self.probabilities) != len(self.truths):
            raise ValueError("probabilities and truths must have equal length")
        if any(not isfinite(p) or not 0 <= p <= 1 for p in self.probabilities):
            raise ValueError("probabilities must be finite and in [0,1]")
        if any(y not in (0, 1) for y in self.truths):
            raise ValueError("truths must be binary")


def declaration_precision(runs: Iterable[Run]) -> float | None:
    runs = tuple(runs)
    correct = sum(r.correct for r in runs)
    total = correct + sum(r.incorrect for r in runs)
    return correct / total if total else None


def cost_per_correct(runs: Iterable[Run]) -> float | None:
    runs = tuple(runs)
    correct = sum(r.correct for r in runs)
    return sum(r.spent for r in runs) / correct if correct else None


def brier_score(probabilities: Sequence[float], truths: Sequence[int]) -> float:
    if len(probabilities) != len(truths) or not probabilities:
        raise ValueError("equal non-empty probability and truth sequences required")
    if any(not isfinite(p) or not 0 <= p <= 1 for p in probabilities):
        raise ValueError("probabilities must be finite and in [0,1]")
    if any(y not in (0, 1) for y in truths):
        raise ValueError("truths must be binary")
    return sum((p - y) ** 2 for p, y in zip(probabilities, truths)) / len(truths)


def brier_skill(score: float, reference_score: float) -> float:
    if not (isfinite(score) and isfinite(reference_score)) or reference_score <= 0:
        raise ValueError("scores must be finite and reference_score positive")
    return 1 - score / reference_score


def brier_decomposition(probabilities: Sequence[float], truths: Sequence[int], bins: int = 10) -> dict[str, float]:
    """Murphy decomposition: BS = reliability - resolution + uncertainty."""
    score = brier_score(probabilities, truths)
    if bins < 1:
        raise ValueError("bins must be positive")
    n = len(truths)
    base = sum(truths) / n
    groups: list[list[int]] = [[] for _ in range(bins)]
    for i, p in enumerate(probabilities):
        groups[min(int(p * bins), bins - 1)].append(i)
    reliability = resolution = 0.0
    for ids in groups:
        if not ids:
            continue
        weight = len(ids) / n
        forecast = sum(probabilities[i] for i in ids) / len(ids)
        observed = sum(truths[i] for i in ids) / len(ids)
        reliability += weight * (forecast - observed) ** 2
        resolution += weight * (observed - base) ** 2
    uncertainty = base * (1 - base)
    return {"score": score, "reliability": reliability, "resolution": resolution, "uncertainty": uncertainty}


def matched_spend_pairs(left: Iterable[Run], right: Iterable[Run], tolerance: float = 0.0) -> list[tuple[Run, Run]]:
    """Pair policies within world only when realised spend is comparable."""
    if tolerance < 0 or not isfinite(tolerance):
        raise ValueError("tolerance must be finite and non-negative")
    by_world = {r.world_id: r for r in right}
    pairs = []
    for a in left:
        b = by_world.get(a.world_id)
        if b is not None and abs(a.spent - b.spent) <= tolerance:
            pairs.append((a, b))
    return pairs
