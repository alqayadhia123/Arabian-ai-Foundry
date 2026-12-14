# Arabian AI Foundry

**An Arabic-first, reproducible engineering workspace for the full lifecycle of language models.**

> Status: early scaffold (v0.1.0-dev). This repository is an independent platform implementation; it does not redistribute the notebooks from The Open LLM Toolbox.

## Product scope

The platform is organized around eight lifecycle stages:

1. Data preparation and governance
2. Pre-training and scaling
3. Supervised fine-tuning and parameter-efficient fine-tuning
4. Alignment and reinforcement learning
5. Evaluation and benchmarking
6. Compression and quantization
7. Model serving
8. Local and edge deployment

The first increment provides a documented architecture, a typed stage catalog, a FastAPI service skeleton, and automated backend tests. Training execution, model registry persistence, authentication, and GPU orchestration are not yet implemented.

## Repository layout

- `backend/`: FastAPI application and tests
- `frontend/`: reserved for the Next.js Arabic/English workspace
- `infra/`: local development services
- `docs/`: architecture, roadmap, provenance, and licensing notes
- `catalog/`: platform-owned lifecycle metadata (not copied notebook content)

## Quick start (backend)

```bash
cd backend
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000/docs`.

Run tests:

```bash
cd backend
pip install -r requirements-dev.txt
pytest -q
```

## API

- `GET /health`
- `GET /api/v1/stages`
- `GET /api/v1/stages/{stage_id}`

## Engineering principles

- Evidence-first: distinguish implemented, tested, planned, and unknown.
- Human approval before merge, public release, paid infrastructure, or external model execution.
- Reproducible runs with immutable dataset/model references and recorded environment metadata.
- Arabic-first UX, with RTL support and English technical terminology.
- No claim of model quality, safety, or benchmark performance without reproducible evidence.

## Source relationship and licensing

The initial research reference is [The Open LLM Toolbox](https://github.com/tuwaiq-academy-research/the-open-llm-toolbox). The uploaded archive was inventoried; no clear top-level license file was found in that archive. Therefore its notebooks, assets, and authored content are not copied here. See [LICENSING.md](docs/LICENSING.md) and [PROVENANCE.md](docs/PROVENANCE.md).

## Current status

See [ROADMAP.md](docs/ROADMAP.md) and [ARCHITECTURE.md](docs/ARCHITECTURE.md). This scaffold is not a production-ready training platform.
