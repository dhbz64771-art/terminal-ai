from __future__ import annotations
from typing import Dict, List
import re


def extract_entities(text: str) -> Dict[str, List[str]]:
    emails = re.findall(r"[\w\.-]+@[\w\.-]+", text)
    urls = re.findall(r"https?://\S+", text)
    return {"emails": emails, "urls": urls}
