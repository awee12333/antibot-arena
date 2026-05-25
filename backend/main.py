"""FastAPI app for AntiBot Arena."""

from __future__ import annotations

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from backend.config import APP_DESCRIPTION, APP_TITLE, APP_VERSION
from backend.models.schemas import (
    AnalysisRequest,
    HealthResponse,
    ScanResponse,
    WalletScanRequest,
)
from backend.services.pipeline import run_pipeline

app = FastAPI(title=APP_TITLE, version=APP_VERSION, description=APP_DESCRIPTION)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health", response_model=HealthResponse)
async def health() -> HealthResponse:
    return HealthResponse(status="ok", version=APP_VERSION)


@app.post("/api/wallet/scan", response_model=ScanResponse)
async def wallet_scan(request: WalletScanRequest) -> ScanResponse:
    result = await run_pipeline(wallet_ids=request.wallet_ids, session_id="wallet-scan")
    return ScanResponse(ok=True, result=result)


@app.post("/api/cluster/analyze", response_model=ScanResponse)
async def cluster_analyze(request: AnalysisRequest) -> ScanResponse:
    result = await run_pipeline(wallet_ids=request.wallet_ids, session_id=request.session_id)
    return ScanResponse(ok=True, result=result)


@app.post("/api/anomaly/detect", response_model=ScanResponse)
async def anomaly_detect(request: AnalysisRequest) -> ScanResponse:
    result = await run_pipeline(wallet_ids=request.wallet_ids, session_id=request.session_id)
    return ScanResponse(ok=True, result=result)


@app.post("/api/abuse/score", response_model=ScanResponse)
async def abuse_score(request: AnalysisRequest) -> ScanResponse:
    result = await run_pipeline(wallet_ids=request.wallet_ids, session_id=request.session_id)
    return ScanResponse(ok=True, result=result)


@app.post("/api/enforce/recommend", response_model=ScanResponse)
async def enforce_recommend(request: AnalysisRequest) -> ScanResponse:
    result = await run_pipeline(wallet_ids=request.wallet_ids, session_id=request.session_id)
    return ScanResponse(ok=True, result=result)


@app.get("/api/demo", response_model=ScanResponse)
async def demo() -> ScanResponse:
    result = await run_pipeline(session_id="demo")
    return ScanResponse(ok=True, result=result)
