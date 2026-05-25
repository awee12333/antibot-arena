"""Enforcement Advisor — deterministic mock MiMo synthesis and final action plan."""

from __future__ import annotations
from typing import Any
from backend.agents.base_agent import BaseAgent
from backend.config import MIMO_MODEL_FAST


class EnforcementAdvisorAgent(BaseAgent):
    name = "enforcement_advisor"
    model = MIMO_MODEL_FAST

    async def _mock_response(self, input_data: dict[str, Any]) -> dict[str, Any]:
        abuse = input_data.get("abuse_score", {})
        wallets = input_data.get("wallets", [])
        abuse_score = float(abuse.get("abuse_score", 0.0))

        if abuse_score >= 0.9:
            recommendation = "ban"
            actions = [
                "freeze_rewards_for_cluster",
                "require_manual_review",
                "blacklist_linked_wallets",
            ]
        elif abuse_score >= 0.75:
            recommendation = "flag"
            actions = ["pause_payouts", "step_up_monitoring"]
        elif abuse_score >= 0.5:
            recommendation = "monitor"
            actions = ["increase_behavior_sampling"]
        else:
            recommendation = "clear"
            actions = ["no_action"]

        affected = [w["wallet_id"] for w in wallets if w.get("flags")]
        return {
            "recommendation": recommendation,
            "affected_wallets": affected,
            "actions": actions,
            "summary": "The suspected wallet farm demonstrates repeatable bot-like play patterns, shared infrastructure, and outsized reward extraction pressure.",
            "confidence": 0.93,
        }

    def _mock_tokens(self) -> int:
        return 603
