import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CATALOG = ROOT / "research" / "catalog"


def load_json(name):
    with (CATALOG / name).open(encoding="utf-8") as handle:
        return json.load(handle)


def test_dataset_catalog_has_provenance_and_license_state():
    datasets = load_json("datasets.json")
    assert datasets
    required = {"id", "name", "source", "url", "license_status", "ingestion_status"}
    assert all(required.issubset(item) for item in datasets)
    assert len({item["id"] for item in datasets}) == len(datasets)


def test_unknown_license_resources_are_not_approved_for_ingestion():
    datasets = load_json("datasets.json")
    blocked = [item for item in datasets if item["license_status"] == "unknown_blocked"]
    assert blocked
    assert all(item["ingestion_status"] == "blocked" for item in blocked)


def test_model_and_library_catalog_is_structured():
    catalog = load_json("models-and-libraries.json")
    assert catalog["models"]
    assert catalog["libraries"]
    assert all(item.get("url", "").startswith("https://") for item in catalog["models"])
    assert all(item.get("url", "").startswith("https://") for item in catalog["libraries"])


def test_notebook_catalog_keeps_code_license_separate_from_data_rights():
    notebooks = load_json("notebooks.json")
    assert notebooks
    assert all("notebook_license" in item for item in notebooks)
    assert all("reuse_status" in item for item in notebooks)
