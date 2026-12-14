# Database migrations

## Supabase project

The initial registry schema was applied to the dedicated Arabian AI Foundry
Supabase project through the Supabase migration API. This is recorded in
Supabase's migration history as `registry_initial`. It is **not** automatically
an Alembic revision record.

Set `DATABASE_URL` in your local environment (or deployment secret store).
Use the Supabase Session Pooler URI from **Project Settings → Database →
Connection string → Session pooler** when the runtime does not support direct
IPv6 connectivity. Never commit `.env`, passwords, or service-role keys.

## First-time Alembic baseline

Do not run `alembic upgrade head` against the already-provisioned project:
that would attempt to create tables that already exist.

From `backend/`, first inspect the target database and migration graph:

```bash
python -m pip install -r requirements-dev.txt
alembic heads
alembic current
```

Confirm that the seven registry tables, five enum types, indexes, foreign keys,
and check/unique constraints match
`migrations/versions/0001_registry_initial.py`. Only after that independent
schema comparison, record the existing schema as the Alembic baseline:

```bash
alembic stamp 0001_registry_initial
alembic current
```

Expected current revision: `0001_registry_initial`. Stamping records migration
state; it does not execute DDL. If the schema comparison fails, stop and
reconcile differences before stamping.

For a new empty PostgreSQL database, use `alembic upgrade head` instead.

## Future migrations

Create revisions with `alembic revision --autogenerate -m "description"`,
review generated SQL manually, test against a disposable PostgreSQL database,
then apply with `alembic upgrade head`. Do not use destructive migrations
without an explicit backup and review.

The initial migration creates metadata tables only. It does not import datasets
or model weights. Unknown licenses default to `unknown`; dataset ingestion
defaults to `blocked`; PII and consent reviews default to `pending`.
Keep registry write endpoints disabled until authentication, authorization,
input validation and audit enforcement are implemented.
