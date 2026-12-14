# Roadmap

## Foundation — v0.1 (current PR)
- [x] Create repository baseline and document scope.
- [x] Add read-only eight-stage API catalog.
- [x] Add backend tests and CI workflow.
- [ ] Verify CI on GitHub Actions.
- [ ] Review and approve initial pull request.

## v0.2 — Data and governance
- Dataset registry and immutable dataset versions.
- Provenance, license, consent, and PII review fields.
- Safe upload limits, checksums, validation jobs, and audit events.

## v0.3 — Experiments and model registry
- Experiment/run schema and reproducible configuration snapshots.
- Model artifacts, lineage, evaluation linkage, and approval gates.

## v0.4 — Training integrations
- Adapter-based SFT/PEFT and pre-training job specifications.
- Isolated worker execution; no arbitrary notebook execution in the API.

## v0.5 — Evaluation and deployment
- Arabic and multilingual evaluation suites with dataset/model version pinning.
- Compression, serving, and local/edge deployment profiles.

## v1.0 — Collaborative platform
- Next.js workspace, Arabic RTL/English LTR, authentication, RBAC, audit log, observability, and documented deployment.

## Release gates
No stage is marked complete until its implementation, tests, security review, and reproducibility evidence are recorded. No merge or production deployment is implied by this roadmap.
