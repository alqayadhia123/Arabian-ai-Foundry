# Research Resource Intake Policy

## Purpose

Arabian AI Foundry indexes external Kaggle, Hugging Face, GitHub and academic resources without assuming that discoverability grants reuse rights.

## Mandatory intake record

Each dataset, model, notebook or package must have:
- Canonical source URL and maintainer/owner.
- Exact version, release, commit or Kaggle version identifier.
- License identifier and a captured license URL/text; use `unknown` when unresolved.
- Original source/provenance and attribution requirements.
- Intended use: research, internal experiment, commercial use, redistribution.
- Privacy, consent, PII, sensitive-content and platform-terms review where applicable.
- File hashes for any approved downloaded artifact.
- Reviewer, review date and approval decision.

## Hard stops

- Unknown or ambiguous license: no ingestion, training, mirroring or redistribution.
- Personal data or scraped social content: no use until privacy, consent, platform terms and lawful basis are reviewed.
- Model card with gated access: do not bypass access controls or redistribute weights.
- Dataset split contamination or duplicate leakage: do not publish benchmark claims.
- Notebook says Apache-2.0: this covers notebook code only as stated by its author; it does not automatically cover data, model weights, external code or generated artifacts.

## Kaggle execution controls

- Use Kaggle's supported notebook runtime and versioned data sources.
- Keep Kaggle API credentials in secret storage; never commit `kaggle.json` or API tokens.
- Record accelerator type, internet setting, notebook version, input dataset versions, package versions, random seed, elapsed time, and outputs.
- Do not assume a GPU model, quota, availability or internet access; detect runtime capabilities at execution time.
- Avoid committing datasets and model weights to this public Git repository.

## Pilot acceptance gates

1. Rights review passes.
2. Dataset schema, language/dialect distribution, label quality, duplicates and leakage are inspected.
3. Baseline and evaluation split are frozen.
4. Training configuration and environment are pinned.
5. Metrics include macro-F1 where class imbalance is possible, per-class results, confusion matrix and confidence intervals where appropriate.
6. Human review is included for generative quality and dialect adequacy.
7. Results include limitations and provenance; no performance claim without a saved run artifact.

## Initial implementation boundary

The catalog currently records research candidates only. No external datasets, models or notebook source files are copied into this repository.
