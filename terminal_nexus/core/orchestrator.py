from __future__ import annotations
from typing import Any
from terminal_nexus.core.event_bus import EventBus
from terminal_nexus.core.session_manager import SessionManager
from terminal_nexus.core.executor import Executor
from terminal_nexus.core.quantum_memory import QuantumMemory
from terminal_nexus.core.reasoning_engine import ReasoningEngine
from terminal_nexus.terminal.shell import Shell
from terminal_nexus.ai.gemini_engine import GeminiEngine
from terminal_nexus.utils.config_manager import ConfigManager


class Orchestrator:
    def __init__(self, config: dict[str, Any]):
        self.config = config
        self.bus = EventBus()
        self.sessions = SessionManager()
        self.exec = Executor()
        self.memory = QuantumMemory(dim=self.config.get("memory", {}).get("dim", 768))
        self.reason = ReasoningEngine()
        self.ai = GeminiEngine(config.get("ai", {}))

    def start(self):
        self.exec.start()
        self.sessions.create()

    def start_shell(self):
        self.start()
        shell = Shell(self)
        shell.run()

    def ask(self, prompt: str) -> str:
        return self.ai.generate(prompt)
