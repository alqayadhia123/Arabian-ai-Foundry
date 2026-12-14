"""Read-only registry endpoints; writes are disabled until authentication/RBAC exists."""
import uuid
from fastapi import APIRouter, Depends, Query
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.db import get_db
from app.models import Dataset, DatasetVersion, ModelRecord, ModelVersion

router = APIRouter(prefix="/api/v1/registry", tags=["registry"])

@router.get("/datasets")
def list_datasets(limit: int = Query(50, ge=1, le=100), db: Session = Depends(get_db)):
    rows = db.scalars(select(Dataset).order_by(Dataset.created_at.desc()).limit(limit)).all()
    return {"items": [{"id": str(x.id), "slug": x.slug, "name": x.name, "source_url": x.source_url} for x in rows], "total": len(rows)}

@router.get("/datasets/{dataset_id}/versions")
def list_dataset_versions(dataset_id: uuid.UUID, db: Session = Depends(get_db)):
    rows = db.scalars(select(DatasetVersion).where(DatasetVersion.dataset_id == dataset_id).order_by(DatasetVersion.created_at.desc())).all()
    return {"items": [{"id": str(x.id), "version": x.version, "license_id": x.license_id, "license_status": x.license_status.value, "ingestion_status": x.ingestion_status, "checksum_sha256": x.checksum_sha256} for x in rows], "total": len(rows)}

@router.get("/models")
def list_models(limit: int = Query(50, ge=1, le=100), db: Session = Depends(get_db)):
    rows = db.scalars(select(ModelRecord).order_by(ModelRecord.created_at.desc()).limit(limit)).all()
    return {"items": [{"id": str(x.id), "slug": x.slug, "name": x.name, "publisher": x.publisher, "source_url": x.source_url} for x in rows], "total": len(rows)}

@router.get("/models/{model_id}/versions")
def list_model_versions(model_id: uuid.UUID, db: Session = Depends(get_db)):
    rows = db.scalars(select(ModelVersion).where(ModelVersion.model_id == model_id).order_by(ModelVersion.created_at.desc())).all()
    return {"items": [{"id": str(x.id), "version": x.version, "license_id": x.license_id, "license_status": x.license_status.value, "approval_status": x.approval_status.value, "checksum_sha256": x.checksum_sha256} for x in rows], "total": len(rows)}
