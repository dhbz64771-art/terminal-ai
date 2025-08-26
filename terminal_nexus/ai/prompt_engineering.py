from __future__ import annotations
from typing import Dict


def build_prompt(intent: str, context: str = "", constraints: Dict[str, str] | None = None) -> str:
    constraints = constraints or {}
    lines = [f"Intent: {intent}"]
    if context:
        lines.append(f"Context:\n{context}")
    if constraints:
        lines.append("Constraints:")
        for k, v in constraints.items():
            lines.append(f"- {k}: {v}")
    return "\n\n".join(lines)
