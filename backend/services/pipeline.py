"""AntiBot Arena multi-agent orchestration pipeline."""

from __future__ import annotations
import asyncio
from typing import Any

from backend.agents.behavior_profiler_agent import BehaviorProfilerAgent
from backend.agents.wallet_clusterer_agent import WalletClustererAgent
from backend.agents.anomaly_detector_agent import AnomalyDetectorAgent
from backend.agents.abuse_scorer_agent import AbuseScorerAgent
from backend.agents.enforcement_advisor_agent import EnforcementAdvisorAgent
from backend.services.data_service import fetch_wallet_data


async def run_pipeline(
    wallet_ids: list[str] | None = None,
    session_id: str = "demo-session",
    mock: bool = True,
) -> dict[str, Any]:
    wallet_ids = wallet_ids or []
    input_data = fetch_wallet_data(wallet_ids)

    profiler = BehaviorProfilerAgent()
    clusterer = WalletClustererAgent(mock=mock)
    anomaly = AnomalyDetectorAgent(mock=mock)
    scorer = AbuseScorerAgent(mock=mock)
    advisor = EnforcementAdvisorAgent(mock=mock)

    profile_run = await profiler.run(input_data)

    # Agents 2 and 3 intentionally run in parallel to demonstrate orchestration.
    cluster_run, anomaly_run = await asyncio.gather(
        clusterer.run(input_data),
        anomaly.run(input_data),
    )

    scorer_input = {
        **input_data,
        "behavior_profile": profile_run["output"],
        "wallet_clusters": cluster_run["output"],
        "anomalies": anomaly_run["output"],
    }
    score_run = await scorer.run(scorer_input)

    advisor_input = {
        **input_data,
        "behavior_profile": profile_run["output"],
        "wallet_clusters": cluster_run["output"],
        "anomalies": anomaly_run["output"],
        "abuse_score": score_run["output"],
    }
    advice_run = await advisor.run(advisor_input)

    agent_runs = [profile_run, cluster_run, anomaly_run, score_run, advice_run]
    total_tokens = sum(run["tokens_used"] for run in agent_runs)
    total_duration_ms = sum(run["duration_ms"] for run in agent_runs)

    return {
        "session_id": session_id,
        "scenario": input_data.get("scenario"),
        "total_tokens_used": total_tokens,
        "total_duration_ms": total_duration_ms,
        "agent_runs": agent_runs,
        "behavior_profile": profile_run["output"],
        "wallet_clusters": cluster_run["output"],
        "anomalies": anomaly_run["output"],
        "abuse_score": score_run["output"],
        "enforcement": advice_run["output"],
        "status": "ok",
        "error": None,
    }
