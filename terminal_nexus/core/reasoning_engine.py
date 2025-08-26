from __future__ import annotations
from typing import List


class ReasoningEngine:
    def __init__(self):
        pass

    def plan(self, goal: str) -> List[str]:
        steps = [
            f"Understand goal: {goal}",
            "Break into tasks",
            "Verify inputs and constraints",
            "Execute with checks",
            "Review and summarize",
        ]
        return steps

    def verify(self, step: str, context: dict | None = None) -> bool:
        return True
