from __future__ import annotations
from typing import Literal


Intent = Literal[
    "ask", "code", "run", "search", "summarize"
]


def classify_intent(text: str) -> Intent:
    t = text.lower()
    if any(k in t for k in ["run ", "execute", "bash", "shell"]):
        return "run"
    if any(k in t for k in ["code", "implement", "fix", "refactor"]):
        return "code"
    if any(k in t for k in ["search", "google", "web"]):
        return "search"
    if any(k in t for k in ["summarize", "tl;dr"]):
        return "summarize"
    return "ask"
