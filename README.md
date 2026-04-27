# CONFIGFORGE AI

**Compiler-Style AI App Configuration Generator**

ConfigForge AI converts natural language requirements into strict, validated, executable app configuration JSON.

## Why compiler-style generation
Single-shot generation frequently produces cross-layer drift (UI fields not in DB, auth roles not enforced, broken endpoints). ConfigForge AI fixes this by compiling requirements through staged intermediate representations with validation and targeted repair.

## Architecture
```mermaid
flowchart TD
    A[Natural Language Prompt] --> B[Intent Extraction]
    B --> C[Intent IR Validation]
    C --> D[System Design Layer]
    D --> E[Architecture IR Validation]
    E --> F[Schema Generation]
    F --> G[UI/API/DB/Auth/Logic Schemas]
    G --> H[Cross-Layer Validation]
    H --> I{Valid?}
    I -- No --> J[Targeted Repair Engine]
    J --> H
    I -- Yes --> K[Runtime Executor]
    K --> L{Executable?}
    L -- No --> J
    L -- Yes --> M[Final App Config]
    M --> N[Metrics + Evaluation Dashboard]
```

## Pipeline
1. Intent extraction
2. System design
3. Schema generation (DB/API/UI/Auth/Business Logic separately)
4. Refinement normalization
5. Validation (pydantic + cross-layer + logical)
6. Targeted repair
7. Runtime execution/simulation
8. Metrics collection

## Contracts
Pydantic contracts live under `backend/app/compiler/contracts` and enforce strict schema structure for each IR layer and reports.

## Validation strategy
- JSON constraints for model outputs.
- Pydantic required-field/type checks.
- Cross-layer consistency checks.
- Logical requirement checks against prompt intent.

## Targeted repair
Repairs are layer-specific (API/UI/Auth/DB) and bounded by mode (`fast=1 round`, `quality=3 rounds`). No blind full regeneration.

## Runtime execution
Builds in-memory SQLite schema, registers API routes, simulates CRUD, validates UI bindings and auth rule references.

## Determinism strategy
- Fixed staged generation flow
- stable sorting + normalization
- SHA256 config hash on normalized final config
- stage trace with latency/repair attempts

## Evaluation
`POST /evaluate` executes 20 benchmark prompts and returns per-prompt metrics plus summary rates.

## Fast vs Quality
- **Fast**: lower latency/cost, max 1 repair round.
- **Quality**: fuller reliability, max 3 repair rounds + complete runtime checks.

## Setup
### Backend
```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

### Docker
```bash
docker compose up --build
```

## Environment variables
See `.env.example`.

## API examples
```bash
curl http://localhost:8000/health
curl -X POST http://localhost:8000/generate -H 'content-type: application/json' -d '{"prompt":"Build a CRM with login and payments","mode":"quality"}'
curl -X POST http://localhost:8000/evaluate -H 'content-type: application/json' -d '{"mode":"quality"}'
```

## Demo prompts
- Build me an app.
- Build a CRM with payments.
- Make a public anonymous app where every page requires admin login.

## Known limitations
- Offline generator is deterministic but template-driven.
- LLM-driven generation currently used as optional provider adapter.
- Runtime simulation is schematic, not full HTTP server synthesis.

## Future improvements
- domain-specific intent packs
- richer policy engine / ABAC
- codegen adapters (Next/FastAPI scaffolding from config)
