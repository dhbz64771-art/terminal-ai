from __future__ import annotations
from typing import List
import numpy as np
from terminal_nexus.ai.gemini_engine import GeminiEngine


class EmbeddingManager:
    def __init__(self, engine: GeminiEngine):
        self.engine = engine

    def embed_texts(self, texts: List[str]) -> np.ndarray:
        vecs = [self.engine.embed(t) for t in texts]
        return np.array(vecs, dtype=np.float32)
