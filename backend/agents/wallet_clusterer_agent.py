"""Wallet Clusterer — deterministic mock MiMo reasoning over linked wallets."""

from __future__ import annotations
from typing import Any
from backend.agents.base_agent import BaseAgent
from backend.config import MIMO_MODEL_FAST


class WalletClustererAgent(BaseAgent):
    name = "wallet_clusterer"
    model = MIMO_MODEL_FAST

    async def _mock_response(self, input_data: dict[str, Any]) -> dict[str, Any]:
        wallets = input_data.get("wallets", [])
        cluster_a = [w["wallet_id"] for w in wallets if w.get("ip_hash") == "ip_hash_A"]
        cluster_b = [w["wallet_id"] for w in wallets if w.get("ip_hash") == "ip_hash_B"]
        clusters = [c for c in [cluster_a, cluster_b] if c]
        largest = max((len(c) for c in clusters), default=1)
        sybil_probability = 0.94 if largest >= 3 else 0.28
        return {
            "cluster_count": len(clusters),
            "largest_cluster_size": largest,
            "sybil_probability": sybil_probability,
            "cluster_ids": [f"cluster_{idx+1}" for idx, _ in enumerate(clusters)],
            "reasoning": "Wallets show shared IP/device infrastructure, synchronized creation times, and mirrored reward behavior.",
            "confidence": 0.92,
        }

    def _mock_tokens(self) -> int:
        return 734
