# AntiBot Arena — Implementation Plan

> **Goal:** Build a grant-ready GameFi multi-agent product with FastAPI backend, Next.js frontend, CLI, and tests.

## Phase 1: Project Scaffold

### Task 1: Init project structure
- Create all directories per file structure in eng review
- Create `requirements.txt` with: fastapi, uvicorn, httpx, click, pydantic, pytest, sqlite3
- Create `backend/config.py` with MiMo API base URL and model names
- Create `backend/main.py` with FastAPI app skeleton

### Task 2: Mock data layer
- Create `data/sample_data.json` with realistic seeded data
- Create `backend/services/mock_data.py` that loads and serves sample data
- Verify: `python3 -c "from backend.services.mock_data import get_sample; print(get_sample())"`

## Phase 2: Agent Layer

### Task 3: Agent base class
- Create `backend/agents/base_agent.py` with:
  - `run(input_data) -> dict` interface
  - MiMo API call via httpx
  - Token usage tracking
  - Error handling with fallback

### Task 4: Build Behavior Profiler (deterministic)
- Create `backend/agents/behavior_profiler_agent.py`
- No LLM call — pure data collection and structuring
- Returns structured dict with collected signals

### Task 5: Build Wallet Clusterer (mimo-v2.5)
- Create `backend/agents/wallet_clusterer_agent.py`
- Calls `mimo-v2.5` with structured prompt
- Returns analysis dict with confidence score

### Task 6: Build Anomaly Detector (mimo-v2.5)
- Create `backend/agents/anomaly_detector_agent.py`
- Calls `mimo-v2.5` in parallel with Task 5 agent
- Returns analysis dict

### Task 7: Build Abuse Scorer (mimo-v2.5pro)
- Create `backend/agents/abuse_scorer_agent.py`
- Calls `mimo-v2.5pro` for deeper reasoning
- Returns strategic recommendation dict

### Task 8: Build Enforcement Advisor (mimo-v2.5)
- Create `backend/agents/enforcement_advisor_agent.py`
- Synthesizes all agent outputs into final report
- Returns structured report with summary, metrics, recommendations

### Task 9: Orchestrator
- Create `backend/services/pipeline.py`
- Runs agents in correct order
- Agents 2+3 run via `asyncio.gather()`
- Returns full pipeline result with token totals

## Phase 3: API Layer

### Task 10: FastAPI routes
- Add all routes from eng review to `backend/main.py`
- Each route calls pipeline service
- Returns JSON with agent outputs + metadata
- Add CORS middleware for frontend

### Task 11: Schemas
- Create `backend/models/schemas.py`
- Pydantic models for request/response
- Input validation

## Phase 4: CLI

### Task 12: Click CLI
- Create `cli/main.py` with Click
- Commands: `analyze`, `report`, `demo`
- `demo` command runs pipeline with sample data and prints results

## Phase 5: Tests

### Task 13: API tests
- Create `tests/test_api.py`
- Test each endpoint: 200 response, correct schema, error handling
- Use `TestClient` from FastAPI

### Task 14: Agent tests
- Create `tests/test_agents.py`
- Mock MiMo API responses
- Test each agent with sample input
- Verify output schema

### Task 15: Run all tests
- `pytest tests/ -v`
- Target: 8-12 tests passing

## Phase 6: Frontend

### Task 16: Next.js scaffold
- `npx create-next-app@14 frontend --typescript --tailwind`
- Add dark theme config
- Create base layout with nav

### Task 17: Dashboard page
- KPI cards (4-6 metrics)
- Agent status strip
- Recent activity feed
- GameFi dark aesthetic

### Task 18: Main workflow page
- Input form or scenario selector
- Agent pipeline visualization
- Results panel with cards and charts
- Final recommendation section

### Task 19: Agent feed component
- Real-time style log
- Color-coded by agent
- Token count per agent

## Phase 7: Demo Assets

### Task 20: demo.html
- Static single-file dashboard
- No server needed
- Used for screenshots and video

### Task 21: Screenshots
- 4 proof images: architecture, tests, tokens, frontend
- Save to `/tmp/proof_antibot-arena/`

### Task 22: Video demo
- Record demo.html with CloakBrowser
- Add voiceover narration
- Output: `antibot-arena_demo.mp4`

## Acceptance Criteria
- [ ] All tests passing (`pytest tests/ -v`)
- [ ] API returns valid JSON for all routes
- [ ] Frontend renders without errors
- [ ] CLI `demo` command works
- [ ] demo.html renders correctly
- [ ] 4 proof screenshots captured
- [ ] Video demo recorded with voiceover
- [ ] README explains architecture and grant relevance
