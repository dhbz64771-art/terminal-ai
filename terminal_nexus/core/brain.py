from __future__ import annotations
from typing import Any, Dict
from terminal_nexus.ai.prompt_engineering import build_prompt


class Brain:
    def __init__(self, ai_engine, memory=None, reasoning=None):
        self.ai = ai_engine
        self.memory = memory
        self.reasoning = reasoning

    def think(self, query: str, context: str | None = None, constraints: Dict[str, str] | None = None) -> str:
        prompt = build_prompt(intent="answer", context=context or "", constraints=constraints)
        composed = f"{prompt}\n\nQuery:\n{query}"
        return self.ai.generate(composed)
