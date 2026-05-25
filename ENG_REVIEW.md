# AntiBot Arena — Engineering Review

## Architecture Overview
Multi-agent pipeline with FastAPI backend, Next.js frontend, SQLite storage, and MiMo API for AI reasoning.

## Agent Responsibilities
- **Behavior Profiler**: Deterministic data collection
- **Wallet Clusterer**: MiMo mimo-v2.5 reasoning
- **Anomaly Detector**: MiMo mimo-v2.5 reasoning
- **Abuse Scorer**: MiMo mimo-v2.5pro deep analysis
- **Enforcement Advisor**: MiMo mimo-v2.5 synthesis and reporting

## Parallelism
Agents 2 and 3 run concurrently via `asyncio.gather()` to demonstrate true multi-agent orchestration.

## API Routes
- `/api/wallet/scan`
- `/api/cluster/analyze`
- `/api/anomaly/detect`
- `/api/abuse/score`
- `/api/enforce/recommend`

## File Structure
```
antibot-arena/
├── backend/
│   ├── main.py              # FastAPI app
│   ├── agents/
│   │   ├── behavior_profiler_agent.py
│   │   ├── wallet_clusterer_agent.py
│   │   ├── anomaly_detector_agent.py
│   │   ├── abuse_scorer_agent.py
│   │   ├── enforcement_advisor_agent.py
│   ├── services/
│   │   ├── data_service.py
│   │   └── mock_data.py
│   ├── models/
│   │   └── schemas.py
│   └── config.py
├── frontend/
│   ├── pages/
│   │   ├── index.tsx
│   │   └── dashboard.tsx
│   ├── components/
│   │   ├── AgentFeed.tsx
│   │   ├── KPICards.tsx
│   │   └── ResultsPanel.tsx
│   └── styles/
├── cli/
│   └── main.py
├── tests/
│   ├── test_api.py
│   └── test_agents.py
├── data/
│   └── sample_data.json
├── demo.html
├── README.md
└── requirements.txt
```

## Data Model
- Core entity: analysis session with input params and agent outputs
- Agent run log: agent name, status, tokens used, output
- Results: structured JSON per agent, final recommendation

## Tech Stack
- Python 3.11, FastAPI, SQLite, httpx, asyncio
- Next.js 14, TypeScript, Tailwind CSS
- Click CLI
- MiMo API: `mimo-v2.5` + `mimo-v2.5pro`

## Test Plan
- 8-12 tests minimum
- API endpoint tests (happy path + error)
- Agent logic unit tests
- Mock MiMo API responses for deterministic tests

## Build Risks
- Wallet clustering visuals are complex — use simple graph mock for demo.
- MiMo API latency: use async calls and show loading states
- SQLite concurrency: fine for demo, not for production

## Estimated Build Time
- Backend: 2-3 hours
- Frontend: 2-3 hours
- Tests + CLI: 1 hour
- Demo assets: 1 hour
- Total: ~7-8 hours per project

## Engineering Rating: 9/10
Clean, well-scoped architecture. No over-engineering. Parallelism is real and demonstrable.
