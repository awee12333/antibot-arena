"""Base agent class for AntiBot Arena.

All MiMo-powered agents extend this class.  In demo/test mode the class
returns deterministic mock responses so no live API key is required.
"""

from __future__ import annotations
import os
import time
from typing import Any

import httpx

from backend.config import MIMO_API_BASE_URL, MIMO_API_KEY_ENV


class BaseAgent:
    name: str = "base_agent"
    model: str = "mimo-v2.5"

    def __init__(self, mock: bool = True) -> None:
        """
        Args:
            mock: When True (default) the agent returns deterministic mock
                  responses without calling the MiMo API.
        """
        self.mock = mock
        self._api_key = os.environ.get(MIMO_API_KEY_ENV, "")

    # ── Public interface ──────────────────────────────────────────────────────

    async def run(self, input_data: dict[str, Any]) -> dict[str, Any]:
        """Execute the agent and return a standardised result envelope."""
        start = time.monotonic()
        try:
            if self.mock:
                output = await self._mock_response(input_data)
                tokens = self._mock_tokens()
            else:
                output, tokens = await self._call_mimo(input_data)
        except Exception as exc:  # noqa: BLE001
            elapsed = int((time.monotonic() - start) * 1000)
            return {
                "agent_name": self.name,
                "model": self.model,
                "status": "error",
                "tokens_used": 0,
                "duration_ms": elapsed,
                "output": {},
                "error": str(exc),
            }

        elapsed = int((time.monotonic() - start) * 1000)
        return {
            "agent_name": self.name,
            "model": self.model,
            "status": "ok",
            "tokens_used": tokens,
            "duration_ms": elapsed,
            "output": output,
            "error": None,
        }

    # ── Subclass hooks ────────────────────────────────────────────────────────

    async def _mock_response(self, input_data: dict[str, Any]) -> dict[str, Any]:
        """Override in subclasses to return deterministic mock output."""
        return {}

    def _mock_tokens(self) -> int:
        """Override to return a realistic mock token count."""
        return 512

    def _build_prompt(self, input_data: dict[str, Any]) -> str:
        """Override to build the prompt sent to MiMo."""
        return str(input_data)

    # ── MiMo API call ─────────────────────────────────────────────────────────

    async def _call_mimo(
        self, input_data: dict[str, Any]
    ) -> tuple[dict[str, Any], int]:
        prompt = self._build_prompt(input_data)
        payload = {
            "model": self.model,
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.2,
        }
        headers = {
            "Authorization": f"Bearer {self._api_key}",
            "Content-Type": "application/json",
        }
        async with httpx.AsyncClient(timeout=30) as client:
            resp = await client.post(
                f"{MIMO_API_BASE_URL}/chat/completions",
                json=payload,
                headers=headers,
            )
            resp.raise_for_status()
            data = resp.json()

        content = data["choices"][0]["message"]["content"]
        tokens = data.get("usage", {}).get("total_tokens", 0)
        # Attempt to parse JSON from the model response
        import json
        try:
            output = json.loads(content)
        except Exception:  # noqa: BLE001
            output = {"raw": content}
        return output, tokens
