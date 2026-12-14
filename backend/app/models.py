"""PostgreSQL registry metadata; external files and weights stay in object storage."""
import enum
import uuid
from datetime import datetime
from sqlalchemy import CheckConstraint, DateTime, Enum, ForeignKey, Index, Integer, String, Text, UniqueConstraint, func
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db import Base

class LicenseStatus(str, enum.Enum):
    unknown = "unknown"
    pending = "pending"
    approved = "approved"
    rejected = "rejected"
    restricted = "restricted"

class ReviewStatus(str, enum.Enum):
    pending = "pending"
    approved = "approved"
    needs_changes = "needs_changes"

class Dataset(Base):
    __tablename__ = "datasets"
    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    slug: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    name: Mapped[str] = mapped_column(String(250), nullable=False)
    description: Mapped[str | None] = mapped_column(Text)
    source_url: Mapped[str | None] = mapped_column(Text)
    owner: Mapped[str | None] = mapped_column(String(250))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    versions: Mapped[list["DatasetVersion"]] = relationship(back_populates="dataset")

class DatasetVersion(Base):
    __tablename__ = "dataset_versions"
    __table_args__ = (
        UniqueConstraint("dataset_id", "version", name="uq_dataset_version"),
        CheckConstraint("row_count IS NULL OR row_count >= 0", name="ck_dataset_rows_nonnegative"),
        CheckConstraint("ingestion_status IN ('blocked','metadata_only','approved')", name="ck_dataset_ingestion_status"),
    )
    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    dataset_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("datasets.id", ondelete="RESTRICT"), nullable=False)
    version: Mapped[str] = mapped_column(String(100), nullable=False)
    license_id: Mapped[str] = mapped_column(String(120), nullable=False, default="unknown")
    license_status: Mapped[LicenseStatus] = mapped_column(Enum(LicenseStatus, name="license_status"), nullable=False, default=LicenseStatus.unknown)
    provenance_url: Mapped[str | None] = mapped_column(Text)
    checksum_sha256: Mapped[str | None] = mapped_column(String(64))
    storage_uri: Mapped[str | None] = mapped_column(Text)
    row_count: Mapped[int | None] = mapped_column(Integer)
    schema_json: Mapped[dict] = mapped_column(JSONB, nullable=False, default=dict)
    language_metadata: Mapped[dict] = mapped_column(JSONB, nullable=False, default=dict)
    pii_review_status: Mapped[ReviewStatus] = mapped_column(Enum(ReviewStatus, name="review_status"), nullable=False, default=ReviewStatus.pending)
    consent_review_status: Mapped[ReviewStatus] = mapped_column(Enum(ReviewStatus, name="consent_review_status"), nullable=False, default=ReviewStatus.pending)
    ingestion_status: Mapped[str] = mapped_column(String(30), nullable=False, default="blocked")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    dataset: Mapped[Dataset] = relationship(back_populates="versions")

class ModelRecord(Base):
    __tablename__ = "models"
    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    slug: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    name: Mapped[str] = mapped_column(String(250), nullable=False)
    publisher: Mapped[str | None] = mapped_column(String(250))
    source_url: Mapped[str | None] = mapped_column(Text)
    description: Mapped[str | None] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    versions: Mapped[list["ModelVersion"]] = relationship(back_populates="model")

class ModelVersion(Base):
    __tablename__ = "model_versions"
    __table_args__ = (UniqueConstraint("model_id", "version", name="uq_model_version"),)
    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    model_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("models.id", ondelete="RESTRICT"), nullable=False)
    version: Mapped[str] = mapped_column(String(100), nullable=False)
    base_model: Mapped[str | None] = mapped_column(String(250))
    license_id: Mapped[str] = mapped_column(String(120), nullable=False, default="unknown")
    license_status: Mapped[LicenseStatus] = mapped_column(Enum(LicenseStatus, name="license_status"), nullable=False, default=LicenseStatus.unknown)
    source_revision: Mapped[str | None] = mapped_column(String(100))
    checksum_sha256: Mapped[str | None] = mapped_column(String(64))
    artifact_uri: Mapped[str | None] = mapped_column(Text)
    parameters: Mapped[dict] = mapped_column(JSONB, nullable=False, default=dict)
    approval_status: Mapped[ReviewStatus] = mapped_column(Enum(ReviewStatus, name="model_review_status"), nullable=False, default=ReviewStatus.pending)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    model: Mapped[ModelRecord] = relationship(back_populates="versions")

class Artifact(Base):
    __tablename__ = "artifacts"
    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    kind: Mapped[str] = mapped_column(String(60), nullable=False)
    uri: Mapped[str] = mapped_column(Text, nullable=False)
    checksum_sha256: Mapped[str] = mapped_column(String(64), nullable=False)
    size_bytes: Mapped[int | None] = mapped_column(Integer)
    media_type: Mapped[str | None] = mapped_column(String(150))
    source_revision: Mapped[str | None] = mapped_column(String(100))
    metadata_json: Mapped[dict] = mapped_column(JSONB, nullable=False, default=dict)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)

class LicenseReview(Base):
    __tablename__ = "license_reviews"
    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    resource_type: Mapped[str] = mapped_column(String(30), nullable=False)
    resource_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), nullable=False)
    license_id: Mapped[str] = mapped_column(String(120), nullable=False)
    license_url: Mapped[str | None] = mapped_column(Text)
    status: Mapped[LicenseStatus] = mapped_column(Enum(LicenseStatus, name="license_review_status"), nullable=False, default=LicenseStatus.unknown)
    reviewer: Mapped[str | None] = mapped_column(String(250))
    notes: Mapped[str | None] = mapped_column(Text)
    reviewed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)

class AuditEvent(Base):
    __tablename__ = "audit_events"
    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    actor: Mapped[str] = mapped_column(String(250), nullable=False, default="system")
    action: Mapped[str] = mapped_column(String(120), nullable=False)
    resource_type: Mapped[str] = mapped_column(String(60), nullable=False)
    resource_id: Mapped[str | None] = mapped_column(String(100))
    details: Mapped[dict] = mapped_column(JSONB, nullable=False, default=dict)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)

Index("ix_dataset_versions_license_status", DatasetVersion.license_status)
Index("ix_model_versions_license_status", ModelVersion.license_status)
Index("ix_audit_events_created_at", AuditEvent.created_at)
