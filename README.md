# AntiBot Arena

AntiBot Arena is a focused fullstack MVP for GameFi bot, sybil farm, and reward abuse detection. It demonstrates a deterministic 5-agent pipeline inspired by MiMo API workflows, exposed through FastAPI, a Click CLI, sample data, tests, and a static dark-theme dashboard for demos.

## What’s included

- `backend/` FastAPI app and agent orchestration
- `backend/services/pipeline.py` with real `asyncio.gather()` parallelism for agents 2 and 3
- `backend/models/schemas.py` Pydantic request/response models
- `cli/main.py` Click CLI with `scan`, `report`, and `demo`
- `data/sample_data.json` seeded GameFi wallet/session/economy data
- `tests/` API and agent tests
- `demo.html` static GameFi-themed dashboard
- `frontend/` scaffold directories for future Next.js expansion

## Agent architecture

1. **Behavior Profiler** — deterministic signal collection
2. **Wallet Clusterer** — mock `mimo-v2.5` cluster reasoning
3. **Anomaly Detector** — mock `mimo-v2.5` anomaly reasoning
4. **Abuse Scorer** — mock `mimo-v2.5pro` strategic scoring
5. **Enforcement Advisor** — mock `mimo-v2.5` recommendation synthesis

Agents 2 and 3 run concurrently via `asyncio.gather()`.

## API routes

- `GET /health`
- `POST /api/wallet/scan`
- `POST /api/cluster/analyze`
- `POST /api/anomaly/detect`
- `POST /api/abuse/score`
- `POST /api/enforce/recommend`
- `GET /api/demo`

## Local setup

```bash
cd /home/ubuntu/projects/project5/antibot-arena
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest tests/ -v
uvicorn backend.main:app --reload
```

## CLI usage

```bash
python -m cli.main demo
python -m cli.main scan --wallet 0xABCD1234
python -m cli.main report
```

## Demo narrative

The sample dataset represents a GameFi wallet farm with synchronized account creation, shared infrastructure, repetitive match behavior, and disproportionate reward claims. The orchestrator produces a deterministic final recommendation suitable for screenshots, recordings, and grant demos.

## Token usage note

This MVP uses deterministic mock MiMo responses for reproducibility. Token counts are fixed mock values surfaced per agent and aggregated in the pipeline output.

## Grant relevance

AntiBot Arena is grant-ready because it demonstrates:

- a non-trivial multi-agent workflow
- visible orchestration and explainable reasoning
- a practical GameFi abuse prevention use case
- deterministic demos for reviewers and screenshots
