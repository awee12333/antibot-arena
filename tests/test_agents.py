from __future__ import annotations

import asyncio

from backend.agents.behavior_profiler_agent import BehaviorProfilerAgent
from backend.agents.wallet_clusterer_agent import WalletClustererAgent
from backend.agents.anomaly_detector_agent import AnomalyDetectorAgent
from backend.agents.abuse_scorer_agent import AbuseScorerAgent
from backend.agents.enforcement_advisor_agent import EnforcementAdvisorAgent
from backend.services.data_service import fetch_wallet_data
from backend.services.pipeline import run_pipeline


def test_behavior_profiler_outputs_signals():
    data = fetch_wallet_data([])
    result = asyncio.run(BehaviorProfilerAgent().run(data))
    assert result["status"] == "ok"
    assert result["output"]["wallet_count"] >= 1
    assert "shared_infra_detected" in result["output"]["signals"]


def test_wallet_clusterer_detects_clusters():
    data = fetch_wallet_data([])
    result = asyncio.run(WalletClustererAgent(mock=True).run(data))
    assert result["status"] == "ok"
    assert result["output"]["cluster_count"] >= 1
    assert result["output"]["sybil_probability"] > 0.5


def test_anomaly_detector_finds_anomalies():
    data = fetch_wallet_data([])
    result = asyncio.run(AnomalyDetectorAgent(mock=True).run(data))
    assert result["status"] == "ok"
    assert result["output"]["anomalies_found"] >= 2
    assert result["output"]["severity"] in {"high", "critical"}


def test_abuse_scorer_returns_high_risk():
    data = fetch_wallet_data([])
    result = asyncio.run(
        AbuseScorerAgent(mock=True).run(
            {
                **data,
                "wallet_clusters": {"sybil_probability": 0.94},
                "anomalies": {"anomalies_found": 4},
            }
        )
    )
    assert result["status"] == "ok"
    assert result["output"]["abuse_score"] >= 0.75
    assert result["output"]["risk_level"] in {"high", "critical"}


def test_enforcement_advisor_recommends_action():
    data = fetch_wallet_data([])
    result = asyncio.run(
        EnforcementAdvisorAgent(mock=True).run(
            {**data, "abuse_score": {"abuse_score": 0.95}}
        )
    )
    assert result["status"] == "ok"
    assert result["output"]["recommendation"] in {"ban", "flag"}
    assert len(result["output"]["actions"]) >= 1


def test_pipeline_aggregates_outputs():
    result = asyncio.run(run_pipeline(session_id="test-pipeline"))
    assert result["status"] == "ok"
    assert len(result["agent_runs"]) == 5
    assert result["total_tokens_used"] > 0
