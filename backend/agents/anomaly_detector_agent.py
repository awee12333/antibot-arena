"""Anomaly Detector — deterministic mock MiMo reasoning over gameplay anomalies."""

from __future__ import annotations
from typing import Any
from backend.agents.base_agent import BaseAgent
from backend.config import MIMO_MODEL_FAST


class AnomalyDetectorAgent(BaseAgent):
    name = "anomaly_detector"
    model = MIMO_MODEL_FAST

    async def _mock_response(self, input_data: dict[str, Any]) -> dict[str, Any]:
        wallets = input_data.get("wallets", [])
        anomalies = []
        if any(w.get("win_rate", 0) > 0.9 for w in wallets):
            anomalies.append("extreme_win_rate")
        if any(w.get("daily_reward_claims", 0) >= 23 for w in wallets):
            anomalies.append("claim_farming")
        if any(w.get("unique_opponents", 999) <= 4 for w in wallets):
            anomalies.append("opponent_rotation_abuse")
        if any(w.get("avg_session_duration_s", 9999) <= 45 for w in wallets):
            anomalies.append("scripted_short_sessions")

        severity = "critical" if len(anomalies) >= 4 else "high" if len(anomalies) >= 2 else "medium"
        return {
            "anomalies_found": len(anomalies),
            "anomaly_types": anomalies,
            "severity": severity,
            "reasoning": "Gameplay telemetry indicates synchronized farming loops and non-human session regularity.",
            "confidence": 0.9,
        }

    def _mock_tokens(self) -> int:
        return 688
