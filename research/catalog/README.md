# Arabic LLM Research Catalog

This catalog is a discovery and triage register for Arabian AI Foundry. A listing is **not** an endorsement, license grant, dataset import, model download, or reproducibility claim.

## Status vocabulary

- `candidate`: relevant resource found; requires technical and rights review.
- `reference-only`: useful for learning or comparison; not approved for redistribution.
- `blocked-license`: license is unknown, ambiguous, or explicitly points to third-party rights.
- `approved-for-pilot`: rights and data quality reviewed for a limited experiment (none are approved yet).

## Initial findings

### Kaggle datasets

| Resource | What it offers | Initial disposition |
|---|---|---|
| [SANAD Arabic News Articles](https://www.kaggle.com/datasets/haithemhermessi/sanad-dataset) | Arabic news classification; page describes 190k+ articles, with a 45.5k Khaleej subset | Candidate; verify exact downloadable version, source rights, class balance and splits |
| [Arabic Conversational Dataset](https://www.kaggle.com/ahmedkaramdev/arabic-conversational-dataset) | 230k+ Ask.fm question-answer pairs | Blocked: Kaggle lists license as Unknown; also review privacy/consent and platform terms |
| [Moroccan Arabic sentiment competition](https://www.kaggle.com/competitions/sentiment-analysis-on-moroccan-arabic-dialect) | 1,920 training and 240 test comments; positive/negative labels | Candidate for dialect robustness only; small and Moroccan-specific |
| [330K Arabic Sentiment Reviews Dataset creator profile](https://www.kaggle.com/abdallaellaithy) | Creator profile identifies a 330K Arabic sentiment review dataset | Candidate; resolve exact dataset page, license, provenance and label methodology before use |

### Kaggle notebooks and models

- [BERT for Arabic texts classification](https://www.kaggle.com/code/ahmedmoabbas/bert-for-arabic-texts-classification) — Kaggle page states Apache-2.0 for the notebook. Dataset rights remain separate.
- [Fine-tuning AraBERT (Arabic Dialect)](https://www.kaggle.com/code/fadyelkbeer/fine-tuning-arabert-arabic-dialect) — page reports a successful historical GPU P100 run and Apache-2.0 notebook license; re-run in a fresh environment before adopting.
- [Arabic Dialect Identification](https://www.kaggle.com/code/bechirbentekfa/arabic-dialect-identification-nlp) — MADAR input; notebook page states Apache-2.0.
- [SANAD text categorization](https://www.kaggle.com/code/mo7amed3twan/arabic-text-categorization-98-acc-svc-logisticreg) — useful classical baseline; do not treat its reported accuracy as a verified Foundry result.
- [Kaggle AraBERT model](https://www.kaggle.com/models/kaggle/arabert) — Arabic BERT model; Kaggle shows a separate software license agreement, so review terms before use.
- [Arabic BERT reference model](https://www.kaggle.com/refs/hf-model/asafaya/bert-base-arabic) — linked Hugging Face model; validate its current model card and license.

### Supporting Arabic model and instruction resources

- [STAR Arabic instruction templates](https://huggingface.co/datasets/KFUPM-JRCAI/star-dataset-templates) — 355 templates, 27 tasks and 87 source datasets; suitable for task taxonomy and evaluation-template design.
- [STAR Arabic instructions](https://huggingface.co/datasets/KFUPM-JRCAI/star-dataset-instructions) — 46,263,378 rows / 31.9 GB; do not make this a default download. Use a documented sample after license and schema review.
- [CIDAR curated ALLaM adapters — 500K](https://huggingface.co/ManarAlrabie/arabic-llm-curated-500k) and [1M](https://huggingface.co/ManarAlrabie/arabic-llm-curated-1m) — PEFT adapters for ALLaM-7B-Instruct-preview; model pages show the ALLaM license. Treat as gated by base-model terms and adapter provenance.
- [Qwen Arabic news analyzer on Kaggle Models](https://www.kaggle.com/models/mohamedsamy16/news-model) — community LoRA example based on Qwen2.5-1.5B-Instruct, about 2,950 synthetic-labeled examples; benchmark independently and inspect data-generation provenance.

## Recommended pilot sequence

1. **Dataset governance first:** build metadata records and license checks; do not bulk-download datasets.
2. **Classical and encoder baseline:** SANAD + AraBERT; report macro-F1, per-class F1, confusion matrix, split strategy and duplicate leakage checks.
3. **Dialect robustness:** use MADAR-linked material and the Moroccan competition only as geographically bounded test material. Do not claim it represents all Arabic dialects.
4. **Instruction-tuning feasibility:** inspect STAR templates first; then sample a small, license-cleared subset. Compare a base model against LoRA/QLoRA using fixed seeds and held-out tasks.
5. **Model evaluation:** include ArabicMMLU / Global MMLU Lite Arabic where terms permit, plus task-specific held-out sets and human review.

## Rights and provenance rules

- A Kaggle notebook's Apache-2.0 license does **not** license its input datasets, pretrained model weights, or external files.
- Kaggle's `Unknown` license is a hard stop for ingestion or redistribution.
- Record source URL, owner, version/date, checksum, license text/URL, original data source, consent/PII review, allowed uses, and attribution.
- Do not commit raw datasets, model weights, credentials, Kaggle tokens, or personal data to this public repository.
- Store only metadata, scripts, small synthetic fixtures, and approved derived evaluation outputs.

## Evidence links

- [Masader Arabic NLP dataset catalogue](https://arbml.github.io/masader/)
- [Kaggle Notebooks documentation](https://www.kaggle.com/docs/notebooks)
- [Kaggle Models documentation](https://www.kaggle.com/docs/models)
- [Unsloth Kaggle notebooks](https://unsloth.ai/docs/get-started/unsloth-notebooks)

## Validation note

Catalog JSON is covered by `backend/tests/test_research_catalog.py`. The test suite is pending a GitHub Actions run on the latest PR head; historical workflow results are not substituted for that run.
