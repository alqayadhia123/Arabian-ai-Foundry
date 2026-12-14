# Arabian AI Foundry

**Arabic-first, evidence-driven workspace for the full LLM engineering lifecycle.**

Arabian AI Foundry is an independent platform project for organizing Arabic and multilingual model research, dataset governance, experiments, fine-tuning, evaluation, compression, serving, and edge deployment.

> The project is under active development. The current branch is a foundation and research catalog, not a production-ready training platform.

## Project scope

The platform follows eight lifecycle stages:

1. Data governance and preparation
2. Pre-training and scaling
3. Supervised fine-tuning and PEFT
4. Alignment and reinforcement learning
5. Evaluation and safety
6. Compression and quantization
7. Model serving
8. Local and edge inference

## Current implementation

- FastAPI read-only health and lifecycle catalog endpoints.
- Automated backend test workflow.
- PostgreSQL local development compose file (database persistence and migrations are not yet implemented).
- Arabic NLP resource catalog covering Kaggle datasets, notebooks, models and supporting libraries.
- Dataset/model/notebook intake policy with explicit license and provenance gates.

## Research catalog

- [Arabic LLM research catalog](research/catalog/README.md)
- [Dataset candidates](research/catalog/datasets.json)
- [Kaggle notebooks](research/catalog/notebooks.json)
- [Models and libraries](research/catalog/models-and-libraries.json)
- [Research resource intake policy](docs/research-selection-policy.md)

Catalog entries are research leads only. They are not automatically approved for download, training, redistribution, or commercial use. Dataset, notebook, model-weight and source-code licenses must be checked independently.

## API

From `backend/`:

```bash
python -m pip install -r requirements-dev.txt
python -m uvicorn app.main:app --reload
```

- `GET /health`
- `GET /api/v1/stages`
- `GET /api/v1/stages/{stage_id}`

Run tests:

```bash
python -m pytest -q
```

## Architecture and governance

- [Architecture](docs/ARCHITECTURE.md)
- [Roadmap](docs/ROADMAP.md)
- [Licensing status](docs/LICENSING.md)
- [Research provenance](docs/PROVENANCE.md)
- [Research resource intake policy](docs/research-selection-policy.md)

## Security and responsible use

- Never commit datasets, model weights, Kaggle credentials, API tokens, or personal data.
- Unknown or ambiguous licenses block ingestion and redistribution.
- Arbitrary notebook execution is not performed inside the API process.
- Model training and deployment require isolated workers, resource limits, approval gates, and auditable run metadata.

## Language

The project targets Arabic RTL and English LTR experiences. Arabic dialect evaluation must be regionally explicit; one dialect dataset must not be treated as representative of all Arabic varieties.
