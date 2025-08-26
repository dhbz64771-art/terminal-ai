from __future__ import annotations
from dataclasses import dataclass
from typing import List, Tuple
import numpy as np


@dataclass
class MemoryRecord:
    text: str
    vector: np.ndarray
    meta: dict


class QuantumMemory:
    def __init__(self, dim: int = 768):
        self.dim = dim
        self.store: List[MemoryRecord] = []

    def add(self, text: str, vector: np.ndarray, meta: dict | None = None):
        meta = meta or {}
        if vector.shape[-1] != self.dim:
            raise ValueError("Vector dim mismatch")
        self.store.append(MemoryRecord(text, vector.astype(np.float32), meta))

    def search(self, query_vec: np.ndarray, top_k: int = 5) -> List[Tuple[float, MemoryRecord]]:
        if not self.store:
            return []
        A = np.stack([rec.vector for rec in self.store])
        q = query_vec.astype(np.float32)
        A_norm = A / (np.linalg.norm(A, axis=1, keepdims=True) + 1e-8)
        q_norm = q / (np.linalg.norm(q) + 1e-8)
        scores = A_norm @ q_norm
        idx = np.argsort(-scores)[:top_k]
        return [(float(scores[i]), self.store[i]) for i in idx]
