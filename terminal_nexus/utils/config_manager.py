from __future__ import annotations
import os
import yaml
from typing import Any, Dict


class ConfigManager:
    @staticmethod
    def load(path: str, profile: str | None = None) -> Dict[str, Any]:
        with open(path, "r") as f:
            cfg = yaml.safe_load(f) or {}
        if profile and "profiles" in cfg:
            prof = cfg["profiles"].get(profile, {})
            cfg = {**cfg, **prof}
        return cfg
