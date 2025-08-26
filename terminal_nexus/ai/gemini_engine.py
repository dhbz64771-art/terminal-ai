from __future__ import annotations
import os
import requests
from typing import Any, Dict, Optional
from cachetools import TTLCache
from tenacity import retry, stop_after_attempt, wait_exponential


class GeminiEngine:
    def __init__(self, cfg: Dict[str, Any]):
        # API details are loaded from config/env; no hard-coded secrets in code
        self.API_KEY = cfg.get("api_key") or os.getenv("GEMINI_API_KEY") or ""
        if not self.API_KEY:
            raise ValueError("Gemini API key is required. Set ai.api_key in config or GEMINI_API_KEY env var.")
        self.MODEL = cfg.get("model") or "gemini-2.5-pro"
        self.BASE_URL = cfg.get("base_url") or f"https://generativelanguage.googleapis.com/v1beta/models/{self.MODEL}:generateContent"
        self.max_tokens = int(cfg.get("max_tokens", 600000))
        self.timeout = int(cfg.get("timeout", 800))
        # Embedding model endpoint
        self.EMBED_MODEL = cfg.get("embed_model", "text-embedding-004")
        self.EMBED_URL = f"https://generativelanguage.googleapis.com/v1beta/models/{self.EMBED_MODEL}:embedContent"
        self._cache = TTLCache(maxsize=256, ttl=300)

    def _headers(self):
        return {"Content-Type": "application/json"}

    def _bounded_tokens(self) -> int:
        # Real-world safety: clamp to a reasonable service limit to avoid request failures
        return min(self.max_tokens, 8192)

    @retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, max=10))
    def generate(self, prompt: str, system: Optional[str] = None) -> str:
        cache_key = (prompt, system)
        if cache_key in self._cache:
            return self._cache[cache_key]
        user_text = prompt if not system else f"System: {system}\nUser: {prompt}"
        payload = {
            "contents": [
                {"role": "user", "parts": [{"text": user_text}]}
            ],
            "generationConfig": {"maxOutputTokens": self._bounded_tokens()}
        }
        params = {"key": self.API_KEY}
        resp = requests.post(self.BASE_URL, json=payload, headers=self._headers(), params=params, timeout=self.timeout)
        resp.raise_for_status()
        data = resp.json()
        text = self._extract_text(data)
        self._cache[cache_key] = text
        return text

    def _extract_text(self, data: Dict[str, Any]) -> str:
        # Robustly parse model output across minor schema variations
        try:
            cands = data.get("candidates", [])
            for c in cands:
                content = c.get("content", {})
                parts = content.get("parts") or []
                for p in parts:
                    if "text" in p:
                        return p["text"]
            # Some responses may include 'promptFeedback' with block reason
            pf = data.get("promptFeedback") or {}
            if pf.get("blockReason"):
                return f"[Blocked: {pf.get('blockReason')}]"
        except Exception:
            pass
        return str(data)

    @retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, max=10))
    def embed(self, text: str) -> list[float]:
        payload = {
            "model": f"models/{self.EMBED_MODEL}",
            "content": {"parts": [{"text": text}]},
        }
        params = {"key": self.API_KEY}
        resp = requests.post(self.EMBED_URL, json=payload, headers=self._headers(), params=params, timeout=self.timeout)
        resp.raise_for_status()
        data = resp.json()
        # Try both 'embedding' and 'embeddings' shapes
        vec = None
        if isinstance(data, dict):
            if "embedding" in data and isinstance(data["embedding"], dict):
                vec = data["embedding"].get("values")
            elif "embeddings" in data and isinstance(data["embeddings"], list) and data["embeddings"]:
                v = data["embeddings"][0]
                vec = v.get("values") if isinstance(v, dict) else None
        if not vec:
            raise ValueError(f"Unexpected embedding response: {data}")
        return [float(x) for x in vec]
