from __future__ import annotations
from typing import Any
import subprocess
from terminal_nexus.core.event_bus import EventBus
from terminal_nexus.core.session_manager import SessionManager
from terminal_nexus.core.executor import Executor
from terminal_nexus.core.quantum_memory import QuantumMemory
from terminal_nexus.core.reasoning_engine import ReasoningEngine
from terminal_nexus.terminal.shell import Shell
from terminal_nexus.ai.gemini_engine import GeminiEngine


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

    def run_cmd(self, cmd: str) -> str:
        p = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        out = p.stdout.strip()
        err = p.stderr.strip()
        return out if p.returncode == 0 else (err or out or f"exit {p.returncode}")

    def code(self, spec: str) -> str:
        system = "You are a senior software engineer. Output code only when appropriate."
        return self.ai.generate(spec, system=system)

    def search(self, query: str) -> str:
        system = "Act as a research assistant. Synthesize concise, source-agnostic answers without fabricating URLs."
        return self.ai.generate(query, system=system)

    def summarize(self, text: str) -> str:
        system = "Summarize the user's content clearly and concisely."
        return self.ai.generate(text, system=system)
