# Database migrations

Set `DATABASE_URL`, then run from `backend/`:

```bash
python -m pip install -r requirements-dev.txt
alembic upgrade head
alembic current
```

The initial migration creates metadata tables only. It does not import datasets or model weights. Unknown licenses default to `unknown`; dataset ingestion defaults to `blocked`; PII and consent reviews default to `pending`. Keep registry write endpoints disabled until authentication, authorization, input validation and audit enforcement are implemented.
