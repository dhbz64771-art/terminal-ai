from __future__ import annotations
import uuid
from dataclasses import dataclass, field
from typing import Dict, Any


@dataclass
class Session:
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    state: Dict[str, Any] = field(default_factory=dict)


class SessionManager:
    def __init__(self):
        self._sessions: Dict[str, Session] = {}
        self._current: str | None = None

    def create(self) -> Session:
        s = Session()
        self._sessions[s.id] = s
        self._current = s.id
        return s

    def get(self, sid: str | None = None) -> Session | None:
        sid = sid or self._current
        return self._sessions.get(sid) if sid else None

    def set_state(self, key: str, value: Any, sid: str | None = None):
        s = self.get(sid)
        if s:
            s.state[key] = value

    def get_state(self, key: str, default: Any = None, sid: str | None = None) -> Any:
        s = self.get(sid)
        return s.state.get(key, default) if s else default
