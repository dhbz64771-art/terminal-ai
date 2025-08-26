from collections import defaultdict
from typing import Callable, Dict, List, Any


class EventBus:
    def __init__(self):
        self._subs: Dict[str, List[Callable[[Any], None]]] = defaultdict(list)

    def subscribe(self, event: str, handler: Callable[[Any], None]):
        self._subs[event].append(handler)

    def publish(self, event: str, payload: Any = None):
        for h in list(self._subs.get(event, [])):
            try:
                h(payload)
            except Exception:
                # swallow handler errors to avoid cascade; handlers should log
                pass
