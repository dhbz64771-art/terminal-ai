import queue
import subprocess
import threading
from dataclasses import dataclass
from typing import Optional


@dataclass(order=True)
class PrioritizedCmd:
    priority: int
    cmd: str


class Executor:
    def __init__(self, max_workers: int = 2):
        self.q: queue.PriorityQueue[PrioritizedCmd] = queue.PriorityQueue()
        self.max_workers = max_workers
        self._threads: list[threading.Thread] = []
        self._stop = threading.Event()

    def start(self):
        for _ in range(self.max_workers):
            t = threading.Thread(target=self._worker, daemon=True)
            t.start()
            self._threads.append(t)

    def stop(self):
        self._stop.set()
        for _ in self._threads:
            self.q.put(PrioritizedCmd(999999, ""))
        for t in self._threads:
            t.join(timeout=1)

    def submit(self, cmd: str, priority: int = 10):
        self.q.put(PrioritizedCmd(priority, cmd))

    def _worker(self):
        while not self._stop.is_set():
            task: Optional[PrioritizedCmd] = self.q.get()
            if task is None or not task.cmd:
                break
            try:
                subprocess.run(task.cmd, shell=True, check=False)
            finally:
                self.q.task_done()
