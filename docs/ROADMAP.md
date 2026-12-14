# Roadmap

## Foundation — v0.1
- [x] Repository baseline, lifecycle catalog, research catalog, and provenance policy.
- [x] FastAPI health and lifecycle endpoints.
- [x] Backend test workflow.
- [x] PostgreSQL registry models for datasets, dataset versions, models, model versions, artifacts, license reviews, and audit events.
- [x] Initial Alembic migration and read-only registry endpoints.
- [ ] Verify GitHub Actions on the latest registry commit.
- [ ] Review and approve the open pull request.

## v0.2 — Data governance and secure writes
- Authentication and RBAC before write endpoints.
- Dataset intake workflow, file-size/type controls, checksum verification, and isolated validation.
- Reviewer workflow for license, provenance, PII, consent, and intended use.
- Immutable dataset versioning and auditable approval transitions.

## v0.3 — Experiments and model registry
- Experiment/run schema and reproducible configuration snapshots.
- Model artifact lineage, evaluation linkage, and approval gates.
- Append-only audit enforcement and migration rollback tests.

## v0.4 — Training integrations
- Adapter-based SFT/PEFT and pre-training job specifications.
- Isolated worker execution; no arbitrary notebook execution in the API.

## v0.5 — Evaluation and deployment
- Arabic and multilingual evaluation suites with dataset/model version pinning.
- Compression, serving, and local/edge deployment profiles.

## v1.0 — Collaborative platform
- Next.js workspace, Arabic RTL/English LTR, authentication, RBAC, observability, and documented deployment.

## Release gates
No stage is marked complete until implementation, tests, security review, migration evidence, and reproducibility evidence are recorded. No merge or production deployment is implied by this roadmap.
