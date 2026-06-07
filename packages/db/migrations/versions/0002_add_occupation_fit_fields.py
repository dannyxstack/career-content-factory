from __future__ import annotations

from alembic import op
import sqlalchemy as sa


revision = "0002_add_occupation_fit_fields"
down_revision = "0001_create_core_tables"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column("occupations", sa.Column("work_intensity", sa.String(length=128), nullable=True))
    op.add_column("occupations", sa.Column("suitable_for", sa.JSON(), nullable=True))


def downgrade() -> None:
    op.drop_column("occupations", "suitable_for")
    op.drop_column("occupations", "work_intensity")

