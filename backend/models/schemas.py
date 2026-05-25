"""Pydantic schemas for AntiBot Arena API."""

from __future__ import annotations
from typing import Any, Optional
from pydantic import BaseModel, Field


# ── Request models ────────────────────────────────────────────────────────────

class WalletScanRequest(BaseModel):
    wallet_ids: list[str] = Field(..., min_length=1, description="List of wallet IDs to scan")
    scenario: Optional[str] = Field(None, description="Named scenario from sample data")
    use_sample_data: bool = Field(True, description="Use built-in sample data for demo")


class AnalysisRequest(BaseModel):
    session_id: str = Field(..., description="Analysis session identifier")
    wallet_ids: list[str] = Field(default_factory=list)
    use_sample_data: bool = True


# ── Agent output models ───────────────────────────────────────────────────────

class AgentRun(BaseModel):
    agent_name: str
    model: Optional[str] = None
    status: str  # "ok" | "error" | "skipped"
    tokens_used: int = 0
    duration_ms: int = 0
    output: dict[str, Any] = Field(default_factory=dict)
    error: Optional[str] = None


class BehaviorProfilerOutput(BaseModel):
    wallet_count: int
    flagged_count: int
    avg_win_rate: float
    avg_session_duration_s: float
    avg_daily_claims: float
    shared_fingerprints: list[str]
    signals: list[str]


class WalletClustererOutput(BaseModel):
    cluster_count: int
    largest_cluster_size: int
    sybil_probability: float
    cluster_ids: list[str]
    reasoning: str
    confidence: float


class AnomalyDetectorOutput(BaseModel):
    anomalies_found: int
    anomaly_types: list[str]
    severity: str  # "low" | "medium" | "high" | "critical"
    reasoning: str
    confidence: float


class AbuseScorerOutput(BaseModel):
    abuse_score: float  # 0.0 – 1.0
    risk_level: str  # "low" | "medium" | "high" | "critical"
    estimated_token_drain: int
    economic_impact_pct: float
    reasoning: str
    confidence: float


class EnforcementAdvisorOutput(BaseModel):
    recommendation: str  # "ban" | "flag" | "monitor" | "clear"
    affected_wallets: list[str]
    actions: list[str]
    summary: str
    confidence: float


# ── Pipeline result ───────────────────────────────────────────────────────────

class PipelineResult(BaseModel):
    session_id: str
    scenario: Optional[str] = None
    total_tokens_used: int = 0
    total_duration_ms: int = 0
    agent_runs: list[AgentRun] = Field(default_factory=list)
    behavior_profile: Optional[BehaviorProfilerOutput] = None
    wallet_clusters: Optional[WalletClustererOutput] = None
    anomalies: Optional[AnomalyDetectorOutput] = None
    abuse_score: Optional[AbuseScorerOutput] = None
    enforcement: Optional[EnforcementAdvisorOutput] = None
    status: str = "ok"
    error: Optional[str] = None


# ── API response wrappers ─────────────────────────────────────────────────────

class ScanResponse(BaseModel):
    ok: bool
    result: PipelineResult


class HealthResponse(BaseModel):
    status: str
    version: str
