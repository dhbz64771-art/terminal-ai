from __future__ import annotations
from prompt_toolkit import PromptSession
from prompt_toolkit.history import InMemoryHistory
from rich.console import Console
from terminal_nexus.ai.intent_classifier import classify_intent


class Shell:
    def __init__(self, orchestrator):
        self.orch = orchestrator
        self.console = Console()
        self.session = PromptSession(history=InMemoryHistory())

    def run(self):
        self.console.print("[bold green]Terminal Nexus Shell[/bold green] - type 'exit' to quit")
        while True:
            try:
                text = self.session.prompt("nexus> ")
            except (EOFError, KeyboardInterrupt):
                break
            if not text or text.strip().lower() in {"exit", "quit"}:
                break
            intent = classify_intent(text)
            if intent == "ask":
                ans = self.orch.ask(text)
                self.console.print(ans)
            elif intent == "run":
                out = self.orch.run_cmd(text.replace('run', '', 1).strip())
                self.console.print(out)
            elif intent == "code":
                self.console.print(self.orch.code(text))
            elif intent == "search":
                self.console.print(self.orch.search(text))
            elif intent == "summarize":
                self.console.print(self.orch.summarize(text))
            else:
                self.console.print(f"Intent '{intent}' not yet implemented.")
