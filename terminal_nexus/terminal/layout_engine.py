from __future__ import annotations


class LayoutEngine:
    def __init__(self):
        self.layout = "default"

    def set_layout(self, name: str):
        self.layout = name
