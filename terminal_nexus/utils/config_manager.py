from __future__ import annotations
import os
import re
import yaml
from typing import Any, Dict


_ENV_PATTERN = re.compile(r"\$\{([^}:]+)(?::-(.*?))?\}")


def _expand_env(value: Any) -> Any:
    if isinstance(value, dict):
        return {k: _expand_env(v) for k, v in value.items()}
    if isinstance(value, list):
        return [_expand_env(v) for v in value]
    if isinstance(value, str):
        def repl(m: re.Match):
            var, default = m.group(1), m.group(2)
            return os.environ.get(var, default or "")
        return _ENV_PATTERN.sub(repl, value)
    return value


class ConfigManager:
    @staticmethod
    def load(path: str, profile: str | None = None) -> Dict[str, Any]:
        with open(path, "r") as f:
            cfg = yaml.safe_load(f) or {}
        if profile and "profiles" in cfg:
            prof = cfg["profiles"].get(profile, {})
            cfg = {**cfg, **prof}
        return _expand_env(cfg)
