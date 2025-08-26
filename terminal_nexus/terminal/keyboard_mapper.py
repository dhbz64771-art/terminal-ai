from __future__ import annotations
from typing import Callable, Dict


class KeyboardMapper:
    def __init__(self):
        self.bindings: Dict[str, Callable[[], None]] = {}

    def bind(self, key: str, fn: Callable[[], None]):
        self.bindings[key] = fn

    def handle(self, key: str):
        if key in self.bindings:
            self.bindings[key]()
