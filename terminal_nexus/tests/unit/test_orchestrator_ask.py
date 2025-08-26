import types
from terminal_nexus.core.orchestrator import Orchestrator

class DummyAI:
    def __init__(self, *_):
        pass
    def generate(self, prompt, system=None):
        return 'ok'

def test_orchestrator_ask(monkeypatch):
    cfg = {'ai': {'api_key': 'x'}, 'memory': {'dim': 8}}
    orch = Orchestrator(cfg)
    # Monkeypatch AI to avoid network
    orch.ai = DummyAI()
    assert orch.ask('hello') == 'ok'
