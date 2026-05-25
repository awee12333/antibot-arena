"""Abuse Scorer — deterministic mock MiMo Pro strategic risk analysis."""

from __future__ import annotations
from typing import Any
from backend.agents.base_agent import BaseAgent
from backend.config import MIMO_MODEL_PRO


class AbuseScorerAgent(BaseAgent):
    name = "abuse_scorer"
    model = MIMO_MODEL_PRO

    async def _mock_response(self, input_data: dict[str, Any]) -> dict[str, Any]:
        cluster = input_data.get("wallet_clusters", {})
        anomaly = input_data.get("anomalies", {})
        economy = input_data.get("economy", {})

        probability = float(cluster.get("sybil_probability", 0.0))
        anomaly_count = int(anomaly.get("anomalies_found", 0))
        economic_impact_pct = float(economy.get("suspected_farm_drain_pct", 0.0))
        abuse_score = round(min(0.99, 0.45 + probability * 0.35 + anomaly_count * 0.06 + economic_impact_pct * 0.4), 2)

        if abuse_score >= 0.9:
            risk_level = "critical"
        elif abuse_score >= 0.75:
            risk_level = "high"
        elif abuse_score >= 0.5:
            risk_level = "medium"
        else:
            risk_level = "low"

        estimated_drain = int(economy.get("total_tokens_in_circulation", 0) * economic_impact_pct)
        return {
            "abuse_score": abuse_score,
            "risk_level": risk_level,
            "estimated_token_drain": estimated_drain,
            "economic_impact_pct": economic_impact_pct,
            "reasoning": "Combined wallet-link and gameplay-anomaly evidence suggests organized reward extraction with material economic impact.",
            "confidence": 0.95,
        }

    def _mock_tokens(self) -> int:
        return 921
