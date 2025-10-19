"""Minimal Gemini API client built on urllib to avoid external dependencies."""
from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any, Dict
from urllib import request


class GeminiAPIError(RuntimeError):
    """Raised when the Gemini API responds with an error payload."""


@dataclass
class GeminiClient:
    api_key: str
    model: str = "gemini-1.5-flash"
    endpoint: str = "https://generativelanguage.googleapis.com/v1beta"

    def generate_summary(self, prompt: str, *, temperature: float = 0.4) -> str:
        """Send a prompt to Gemini and return the generated text."""

        url = f"{self.endpoint}/models/{self.model}:generateContent?key={self.api_key}"
        payload: Dict[str, Any] = {
            "contents": [
                {
                    "parts": [
                        {"text": prompt},
                    ]
                }
            ],
            "generationConfig": {"temperature": temperature},
        }

        data = json.dumps(payload).encode("utf-8")
        req = request.Request(url, data=data, headers={"Content-Type": "application/json"})
        with request.urlopen(req) as response:
            response_data = response.read().decode("utf-8")
        parsed = json.loads(response_data)
        if "candidates" not in parsed:
            raise GeminiAPIError(parsed.get("error", "Unexpected response"))
        candidate = parsed["candidates"][0]
        parts = candidate.get("content", {}).get("parts", [])
        if not parts:
            raise GeminiAPIError("Gemini response missing content parts")
        return "".join(part.get("text", "") for part in parts)
