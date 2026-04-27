from __future__ import annotations

import json
import time
from typing import Any

import requests

from app.core.config import settings


class LLMClient:
    def __init__(self) -> None:
        self.offline_mode = settings.offline_mode
        self.model = settings.openrouter_model

    def generate_json(self, *, prompt: str, temperature: float = 0.0) -> dict[str, Any]:
        if self.offline_mode:
            return {
                "ok": False,
                "offline": True,
                "error": "offline_mode_enabled",
                "data": None,
                "usage": {"tokens": 0, "estimated_cost_usd": 0.0},
            }
        url = "https://openrouter.ai/api/v1/chat/completions"
        headers = {
            "Authorization": f"Bearer {settings.openrouter_api_key}",
            "Content-Type": "application/json",
        }
        payload = {
            "model": self.model,
            "temperature": temperature,
            "messages": [
                {"role": "system", "content": "Return JSON only. No markdown."},
                {"role": "user", "content": prompt},
            ],
            "response_format": {"type": "json_object"},
        }
        started = time.perf_counter()
        try:
            response = requests.post(url, headers=headers, json=payload, timeout=35)
            response.raise_for_status()
            raw = response.json()
            content = raw["choices"][0]["message"]["content"]
            parsed = json.loads(content)
            usage = raw.get("usage", {})
            return {
                "ok": True,
                "offline": False,
                "error": None,
                "data": parsed,
                "usage": {
                    "tokens": usage.get("total_tokens", 0),
                    "estimated_cost_usd": round(usage.get("total_tokens", 0) * 0.000001, 6),
                    "latency_ms": int((time.perf_counter() - started) * 1000),
                },
            }
        except Exception as exc:  # network/provider resilience
            return {
                "ok": False,
                "offline": False,
                "error": str(exc),
                "data": None,
                "usage": {"tokens": 0, "estimated_cost_usd": 0.0},
            }
