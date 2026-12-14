# Arabian AI Foundry

**Arabic-first, evidence-driven workspace for the full LLM engineering lifecycle.**

The platform is under active development. This branch provides a FastAPI foundation, research catalog, and PostgreSQL-backed metadata registries; it is not a production-ready model training platform.

## Current implementation
- FastAPI health, lifecycle catalog, and read-only dataset/model registry endpoints.
- SQLAlchemy 2.x relational models and Alembic initial PostgreSQL migration.
- Dataset and model version metadata, provenance URLs, SHA-256 references, license and privacy review states, artifact metadata, and audit-event schema.
- Automated backend test workflow and Arabic NLP research catalog.

## Database quick start
From the repository root:

```bash
docker compose up -d postgres
cd backend
python -m pip install -r requirements-dev.txt
export DATABASE_URL='postgresql+psycopg://foundry:local-development-only@localhost:5432/foundry'
alembic upgrade head
alembic current
python -m uvicorn app.main:app --reload
```

The local Compose password is for development only. Set a strong secret outside source control in any shared environment.

## Registry API
- `GET /api/v1/registry/datasets`
- `GET /api/v1/registry/datasets/{dataset_id}/versions`
- `GET /api/v1/registry/models`
- `GET /api/v1/registry/models/{model_id}/versions`

These endpoints are read-only. Write operations remain disabled until authentication, authorization/RBAC, request validation, and audit enforcement are implemented.

## Safety and provenance
- Unknown licenses default to `unknown`; dataset ingestion defaults to `blocked`.
- PII and consent reviews default to `pending`.
- Database rows store metadata and object references, not dataset payloads or model weights.
- Catalog entries are research leads, not permission to download, train, redistribute, or commercially use the resources.

## Tests
From `backend/` run `python -m pip install -r requirements-dev.txt` then `python -m pytest -q`.

See [architecture](docs/ARCHITECTURE.md), [roadmap](docs/ROADMAP.md), [licensing](docs/LICENSING.md), [provenance](docs/PROVENANCE.md), and [research intake policy](docs/research-selection-policy.md).
