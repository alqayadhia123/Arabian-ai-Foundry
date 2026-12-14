# Architecture — v0.1 foundation

## System boundaries

The first increment is deliberately a small, independently testable API. It exposes platform-owned metadata for the eight LLM lifecycle stages. It does not execute notebooks, download models, train weights, or provision GPUs.

## Target architecture

- Web workspace: Next.js + TypeScript; Arabic RTL and English LTR; accessible design system.
- API/control plane: FastAPI; typed contracts; authentication and authorization before any write or execution feature.
- Persistence: PostgreSQL for projects, users, dataset/model versions, experiments, evaluations, approvals, and audit events.
- Execution plane: isolated workers/containers with explicit resource limits; optional Redis queue only when asynchronous jobs are introduced.
- Artifact storage: S3-compatible object storage with checksums and immutable references.
- ML integrations: Hugging Face, PyTorch, PEFT/TRL, and serving runtimes through adapters, not hard-coded notebook execution.

## Core entities planned

Project, DatasetVersion, ModelVersion, Experiment, Run, Evaluation, Artifact, Approval, AuditEvent.

Every run should record source revision, dataset and model identifiers, configuration hash, dependency lock, hardware/runtime metadata, random seed, start/end time, and output artifact checksums.

## Security boundaries

- No arbitrary notebook execution in the API process.
- Worker isolation, quotas, timeouts, and allow-listed images are required before execution support.
- Secrets must be stored outside source control and never returned by API responses.
- Public visibility of the repository does not imply public access to future user data or model artifacts.

## Implemented now

- FastAPI app, health endpoint, read-only stage catalog, and tests.

## Not implemented yet

- Database persistence/migrations, authentication/RBAC, frontend, experiment orchestration, model registry, dataset registry, worker isolation, billing, and production observability.
