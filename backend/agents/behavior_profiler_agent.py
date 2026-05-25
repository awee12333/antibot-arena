"""Behavior Profiler — deterministic collector for wallet and gameplay signals."""

from __future__ import annotations
from statistics import mean
from typing import Any


class BehaviorProfilerAgent:
    name = "behavior_profiler"
    model = None

    async def run(self, input_data: dict[str, Any]) -> dict[str, Any]:
        wallets = input_data.get("wallets", [])
        sessions = input_data.get("sessions", [])
        wallet_count = len(wallets)
        flagged_wallets = [w for w in wallets if w.get("flags")]
        avg_win_rate = round(mean([w.get("win_rate", 0.0) for w in wallets]) if wallets else 0.0, 3)
        avg_session_duration_s = round(mean([w.get("avg_session_duration_s", 0.0) for w in wallets]) if wallets else 0.0, 2)
        avg_daily_claims = round(mean([w.get("daily_reward_claims", 0.0) for w in wallets]) if wallets else 0.0, 2)

        ip_counts: dict[str, int] = {}
        fp_counts: dict[str, int] = {}
        for wallet in wallets:
            ip_counts[wallet["ip_hash"]] = ip_counts.get(wallet["ip_hash"], 0) + 1
            fp_counts[wallet["device_fingerprint"]] = fp_counts.get(wallet["device_fingerprint"], 0) + 1

        shared_fingerprints = [
            f"ip:{k}" for k, v in ip_counts.items() if v > 1
        ] + [
            f"device:{k}" for k, v in fp_counts.items() if v > 1
        ]

        repeated_session_pattern = any(s.get("actions") == 18 for s in sessions)
        signals = []
        if flagged_wallets:
            signals.append("wallet_flags_present")
        if shared_fingerprints:
            signals.append("shared_infra_detected")
        if avg_win_rate > 0.9:
            signals.append("abnormally_high_win_rate")
        if avg_daily_claims > 20:
            signals.append("reward_claim_farming")
        if repeated_session_pattern:
            signals.append("repetitive_session_actions")

        return {
            "agent_name": self.name,
            "model": self.model,
            "status": "ok",
            "tokens_used": 0,
            "duration_ms": 1,
            "output": {
                "wallet_count": wallet_count,
                "flagged_count": len(flagged_wallets),
                "avg_win_rate": avg_win_rate,
                "avg_session_duration_s": avg_session_duration_s,
                "avg_daily_claims": avg_daily_claims,
                "shared_fingerprints": shared_fingerprints,
                "signals": signals,
            },
            "error": None,
        }
