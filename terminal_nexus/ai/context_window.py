from __future__ import annotations
from typing import List


class ContextWindow:
    def __init__(self, max_chars: int = 16000):
        self.max_chars = max_chars
        self.buffer: List[str] = []

    def add(self, text: str):
        self.buffer.append(text)
        self._trim()

    def _trim(self):
        joined = "\n\n".join(self.buffer)
        if len(joined) <= self.max_chars:
            return
        while self.buffer and len("\n\n".join(self.buffer)) > self.max_chars:
            self.buffer.pop(0)

    def get(self) -> str:
        return "\n\n".join(self.buffer)
