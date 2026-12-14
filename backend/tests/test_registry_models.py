from sqlalchemy.dialects import postgresql
from sqlalchemy.schema import CreateTable
from app.db import Base
from app import models

def test_registry_metadata_contains_expected_tables():
    expected = {"datasets", "dataset_versions", "models", "model_versions", "artifacts", "license_reviews", "audit_events"}
    assert expected.issubset(set(Base.metadata.tables))

def test_dataset_versions_are_unique_and_license_gated():
    table = Base.metadata.tables["dataset_versions"]
    constraints = {c.name for c in table.constraints}
    assert "uq_dataset_version" in constraints
    assert "ck_dataset_ingestion_status" in constraints
    assert "license_status" in table.c

def test_model_versions_have_unique_identity():
    table = Base.metadata.tables["model_versions"]
    assert "uq_model_version" in {c.name for c in table.constraints}
    assert table.c.checksum_sha256 is not None

def test_postgres_ddl_compiles():
    ddl = str(CreateTable(Base.metadata.tables["datasets"]).compile(dialect=postgresql.dialect()))
    assert "CREATE TABLE datasets" in ddl
