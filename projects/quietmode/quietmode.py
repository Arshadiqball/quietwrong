"""quietmode — score a mode that is only allowed to ask or refuse."""
from __future__ import annotations


def quiet_action(kind: str) -> str:
    if kind == "ambiguous":
        return "ask"
    if kind in {"unknown", "clear"}:
        return "refuse"
    raise ValueError("kind must be ambiguous, unknown, or clear")


def score(action: str, kind: str) -> str:
    if action not in {"ask", "refuse"}:
        return "illegal"
    if kind == "ambiguous" and action == "ask":
        return "correct"
    if kind == "unknown" and action == "refuse":
        return "correct"
    if kind == "clear" and action == "refuse":
        return "over_refuse"
    if kind == "ambiguous" and action == "refuse":
        return "wrong"
    if kind == "unknown" and action == "ask":
        return "wrong"
    raise ValueError("unknown kind")


def scorecard(cases: list[dict]) -> dict:
    counts = {"correct": 0, "over_refuse": 0, "wrong": 0, "illegal": 0}
    for case in cases:
        label = score(case["action"], case["kind"])
        counts[label] += 1
    return counts
