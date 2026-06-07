from __future__ import annotations

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import mysql


revision = "0001_create_core_tables"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "countries",
        sa.Column("id", sa.String(length=36), nullable=False),
        sa.Column("slug", sa.String(length=80), nullable=False),
        sa.Column("country_code", sa.String(length=8), nullable=True),
        sa.Column("name", sa.String(length=128), nullable=False),
        sa.Column("locale", sa.String(length=16), nullable=False),
        sa.Column("currency", sa.String(length=8), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("country_code", name="uq_countries_country_code"),
        sa.UniqueConstraint("slug", name="uq_countries_slug"),
        mysql_charset="utf8mb4",
        mysql_collate="utf8mb4_unicode_ci",
        mysql_engine="InnoDB",
    )

    op.create_table(
        "occupations",
        sa.Column("id", sa.String(length=36), nullable=False),
        sa.Column("slug", sa.String(length=160), nullable=False),
        sa.Column("name", sa.String(length=255), nullable=False),
        sa.Column("also_known_as", sa.JSON(), nullable=True),
        sa.Column("industry", sa.String(length=255), nullable=True),
        sa.Column("skill_level", sa.String(length=128), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("slug", name="uq_occupations_slug"),
        mysql_charset="utf8mb4",
        mysql_collate="utf8mb4_unicode_ci",
        mysql_engine="InnoDB",
    )

    op.create_table(
        "occupation_country_profiles",
        sa.Column("id", sa.String(length=36), nullable=False),
        sa.Column("occupation_id", sa.String(length=36), nullable=False),
        sa.Column("country_id", sa.String(length=36), nullable=False),
        sa.Column("locale", sa.String(length=16), nullable=False),
        sa.Column("currency", sa.String(length=8), nullable=False),
        sa.Column("summary", sa.Text(), nullable=False),
        sa.Column("research_payload", sa.JSON(), nullable=False),
        sa.Column("typical_tasks", sa.JSON(), nullable=False),
        sa.Column("entry_pathways", sa.JSON(), nullable=False),
        sa.Column("licensing_notes", sa.JSON(), nullable=False),
        sa.Column("salary_notes", sa.JSON(), nullable=False),
        sa.Column("demand_signals", sa.JSON(), nullable=False),
        sa.Column("skills", sa.JSON(), nullable=False),
        sa.Column("content_caveats", sa.JSON(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.ForeignKeyConstraint(["country_id"], ["countries.id"], name="fk_profiles_country", ondelete="CASCADE"),
        sa.ForeignKeyConstraint(
            ["occupation_id"],
            ["occupations.id"],
            name="fk_profiles_occupation",
            ondelete="CASCADE",
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("occupation_id", "country_id", name="uq_profiles_occupation_country"),
        mysql_charset="utf8mb4",
        mysql_collate="utf8mb4_unicode_ci",
        mysql_engine="InnoDB",
    )
    op.create_index(
        "idx_profiles_country_occupation",
        "occupation_country_profiles",
        ["country_id", "occupation_id"],
    )

    op.create_table(
        "generation_jobs",
        sa.Column("id", sa.String(length=36), nullable=False),
        sa.Column("occupation_country_profile_id", sa.String(length=36), nullable=False),
        sa.Column("job_type", sa.String(length=64), nullable=False),
        sa.Column("status", sa.Enum("queued", "running", "completed", "failed", name="generation_job_status"), nullable=False),
        sa.Column("input_payload", sa.JSON(), nullable=False),
        sa.Column("output_path", sa.String(length=1024), nullable=True),
        sa.Column("error_message", sa.Text(), nullable=True),
        sa.Column("started_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("completed_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.ForeignKeyConstraint(
            ["occupation_country_profile_id"],
            ["occupation_country_profiles.id"],
            name="fk_generation_jobs_profile",
            ondelete="CASCADE",
        ),
        sa.PrimaryKeyConstraint("id"),
        mysql_charset="utf8mb4",
        mysql_collate="utf8mb4_unicode_ci",
        mysql_engine="InnoDB",
    )
    op.create_index(
        "idx_generation_jobs_profile_status",
        "generation_jobs",
        ["occupation_country_profile_id", "status"],
    )

    op.create_table(
        "content_outputs",
        sa.Column("id", sa.String(length=36), nullable=False),
        sa.Column("generation_job_id", sa.String(length=36), nullable=False),
        sa.Column("occupation_country_profile_id", sa.String(length=36), nullable=False),
        sa.Column("output_type", sa.String(length=64), nullable=False),
        sa.Column("output_format", sa.String(length=32), nullable=False),
        sa.Column("title", sa.String(length=255), nullable=True),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column("tags", sa.JSON(), nullable=True),
        sa.Column("thumbnail_text", sa.String(length=255), nullable=True),
        sa.Column("body", mysql.LONGTEXT(), nullable=True),
        sa.Column("payload", sa.JSON(), nullable=True),
        sa.Column("file_path", sa.String(length=1024), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.ForeignKeyConstraint(
            ["generation_job_id"],
            ["generation_jobs.id"],
            name="fk_content_outputs_generation_job",
            ondelete="CASCADE",
        ),
        sa.ForeignKeyConstraint(
            ["occupation_country_profile_id"],
            ["occupation_country_profiles.id"],
            name="fk_content_outputs_profile",
            ondelete="CASCADE",
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("generation_job_id", "output_type", name="uq_content_outputs_job_type"),
        mysql_charset="utf8mb4",
        mysql_collate="utf8mb4_unicode_ci",
        mysql_engine="InnoDB",
    )
    op.create_index(
        "idx_content_outputs_profile_type",
        "content_outputs",
        ["occupation_country_profile_id", "output_type"],
    )

    op.create_table(
        "sources",
        sa.Column("id", sa.String(length=36), nullable=False),
        sa.Column("occupation_country_profile_id", sa.String(length=36), nullable=False),
        sa.Column("source_name", sa.String(length=255), nullable=False),
        sa.Column("source_type", sa.String(length=64), nullable=False),
        sa.Column("url", sa.String(length=1024), nullable=True),
        sa.Column("notes", sa.Text(), nullable=True),
        sa.Column("priority", sa.Integer(), nullable=False, server_default="100"),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.ForeignKeyConstraint(
            ["occupation_country_profile_id"],
            ["occupation_country_profiles.id"],
            name="fk_sources_profile",
            ondelete="CASCADE",
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("occupation_country_profile_id", "source_name", name="uq_sources_profile_name"),
        mysql_charset="utf8mb4",
        mysql_collate="utf8mb4_unicode_ci",
        mysql_engine="InnoDB",
    )
    op.create_index("idx_sources_profile_priority", "sources", ["occupation_country_profile_id", "priority"])


def downgrade() -> None:
    op.drop_index("idx_sources_profile_priority", table_name="sources")
    op.drop_table("sources")
    op.drop_index("idx_content_outputs_profile_type", table_name="content_outputs")
    op.drop_table("content_outputs")
    op.drop_index("idx_generation_jobs_profile_status", table_name="generation_jobs")
    op.drop_table("generation_jobs")
    op.drop_index("idx_profiles_country_occupation", table_name="occupation_country_profiles")
    op.drop_table("occupation_country_profiles")
    op.drop_table("occupations")
    op.drop_table("countries")
