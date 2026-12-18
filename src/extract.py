"""Read / classify a downloaded document with a LOCAL Qwen model via Ollama.

This is the only place the AI model is used — code does the download and checks.
"""
import json

import requests

from . import config


def classify_document(text: str) -> dict:
    """Ask the local Qwen model to classify a document and pull key fields.

    Returns a dict like {"type": "invoice", "account": "...", "period": "..."}.
    """
    prompt = (
        "You are reading an energy supplier document. "
        "Return ONLY JSON with keys: type, account, period, total. "
        "Document text:\n" + text[:4000]
    )
    resp = requests.post(
        f"{config.OLLAMA_URL}/api/generate",
        json={"model": config.QWEN_MODEL, "prompt": prompt, "stream": False},
        timeout=120,
    )
    resp.raise_for_status()
    raw = resp.json().get("response", "{}")
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        return {"raw": raw}  # fall back; let the caller decide
