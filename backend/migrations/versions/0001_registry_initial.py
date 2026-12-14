"""Initial registry schema."""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision = "0001_registry_initial"
down_revision = None
branch_labels = None
depends_on = None

def upgrade() -> None:
    bind = op.get_bind()
    lic = sa.Enum("unknown", "pending", "approved", "rejected", "restricted", name="license_status")
    review = sa.Enum("pending", "approved", "needs_changes", name="review_status")
    consent = sa.Enum("pending", "approved", "needs_changes", name="consent_review_status")
    model_review = sa.Enum("pending", "approved", "needs_changes", name="model_review_status")
    license_review = sa.Enum("unknown", "pending", "approved", "rejected", "restricted", name="license_review_status")
    for enum_type in (lic, review, consent, model_review, license_review):
        enum_type.create(bind, checkfirst=True)
    uid = postgresql.UUID(as_uuid=True)
    js = postgresql.JSONB()
    op.create_table("datasets",
        sa.Column("id", uid, primary_key=True), sa.Column("slug", sa.String(120), nullable=False, unique=True),
        sa.Column("name", sa.String(250), nullable=False), sa.Column("description", sa.Text()),
        sa.Column("source_url", sa.Text()), sa.Column("owner", sa.String(250)),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False))
    op.create_table("dataset_versions",
        sa.Column("id", uid, primary_key=True), sa.Column("dataset_id", uid, sa.ForeignKey("datasets.id", ondelete="RESTRICT"), nullable=False),
        sa.Column("version", sa.String(100), nullable=False), sa.Column("license_id", sa.String(120), nullable=False, server_default="unknown"),
        sa.Column("license_status", lic, nullable=False, server_default="unknown"), sa.Column("provenance_url", sa.Text()),
        sa.Column("checksum_sha256", sa.String(64)), sa.Column("storage_uri", sa.Text()), sa.Column("row_count", sa.Integer()),
        sa.Column("schema_json", js, nullable=False, server_default=sa.text("'{}'::jsonb")),
        sa.Column("language_metadata", js, nullable=False, server_default=sa.text("'{}'::jsonb")),
        sa.Column("pii_review_status", review, nullable=False, server_default="pending"),
        sa.Column("consent_review_status", consent, nullable=False, server_default="pending"),
        sa.Column("ingestion_status", sa.String(30), nullable=False, server_default="blocked"),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.UniqueConstraint("dataset_id", "version", name="uq_dataset_version"),
        sa.CheckConstraint("row_count IS NULL OR row_count >= 0", name="ck_dataset_rows_nonnegative"),
        sa.CheckConstraint("ingestion_status IN ('blocked','metadata_only','approved')", name="ck_dataset_ingestion_status"))
    op.create_index("ix_dataset_versions_license_status", "dataset_versions", ["license_status"])
    op.create_table("models",
        sa.Column("id", uid, primary_key=True), sa.Column("slug", sa.String(120), nullable=False, unique=True),
        sa.Column("name", sa.String(250), nullable=False), sa.Column("publisher", sa.String(250)),
        sa.Column("source_url", sa.Text()), sa.Column("description", sa.Text()),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False))
    op.create_table("model_versions",
        sa.Column("id", uid, primary_key=True), sa.Column("model_id", uid, sa.ForeignKey("models.id", ondelete="RESTRICT"), nullable=False),
        sa.Column("version", sa.String(100), nullable=False), sa.Column("base_model", sa.String(250)),
        sa.Column("license_id", sa.String(120), nullable=False, server_default="unknown"),
        sa.Column("license_status", lic, nullable=False, server_default="unknown"), sa.Column("source_revision", sa.String(100)),
        sa.Column("checksum_sha256", sa.String(64)), sa.Column("artifact_uri", sa.Text()),
        sa.Column("parameters", js, nullable=False, server_default=sa.text("'{}'::jsonb")),
        sa.Column("approval_status", model_review, nullable=False, server_default="pending"),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.UniqueConstraint("model_id", "version", name="uq_model_version"))
    op.create_index("ix_model_versions_license_status", "model_versions", ["license_status"])
    op.create_table("artifacts",
        sa.Column("id", uid, primary_key=True), sa.Column("kind", sa.String(60), nullable=False),
        sa.Column("uri", sa.Text(), nullable=False), sa.Column("checksum_sha256", sa.String(64), nullable=False),
        sa.Column("size_bytes", sa.Integer()), sa.Column("media_type", sa.String(150)), sa.Column("source_revision", sa.String(100)),
        sa.Column("metadata_json", js, nullable=False, server_default=sa.text("'{}'::jsonb")),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False))
    op.create_table("license_reviews",
        sa.Column("id", uid, primary_key=True), sa.Column("resource_type", sa.String(30), nullable=False),
        sa.Column("resource_id", uid, nullable=False), sa.Column("license_id", sa.String(120), nullable=False),
        sa.Column("license_url", sa.Text()), sa.Column("status", license_review, nullable=False, server_default="unknown"),
        sa.Column("reviewer", sa.String(250)), sa.Column("notes", sa.Text()), sa.Column("reviewed_at", sa.DateTime(timezone=True)),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False))
    op.create_table("audit_events",
        sa.Column("id", uid, primary_key=True), sa.Column("actor", sa.String(250), nullable=False, server_default="system"),
        sa.Column("action", sa.String(120), nullable=False), sa.Column("resource_type", sa.String(60), nullable=False),
        sa.Column("resource_id", sa.String(100)), sa.Column("details", js, nullable=False, server_default=sa.text("'{}'::jsonb")),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False))
    op.create_index("ix_audit_events_created_at", "audit_events", ["created_at"])

def downgrade() -> None:
    op.drop_index("ix_audit_events_created_at", table_name="audit_events")
    op.drop_table("audit_events")
    op.drop_table("license_reviews")
    op.drop_table("artifacts")
    op.drop_index("ix_model_versions_license_status", table_name="model_versions")
    op.drop_table("model_versions")
    op.drop_table("models")
    op.drop_index("ix_dataset_versions_license_status", table_name="dataset_versions")
    op.drop_table("dataset_versions")
    op.drop_table("datasets")
    for name in ("license_review_status", "model_review_status", "consent_review_status", "review_status", "license_status"):
        sa.Enum(name=name).drop(op.get_bind(), checkfirst=True)
