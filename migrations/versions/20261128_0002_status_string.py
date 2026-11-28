"""Normalize the legacy tasks.status column to VARCHAR(20).

Revision ID: 20261128_0002
Revises: 20261128_0001
Create Date: 2026-11-28
"""
from alembic import op
import sqlalchemy as sa

revision = "20261128_0002"
down_revision = "20261128_0001"
branch_labels = None
depends_on = None


def _status_type():
    columns = sa.inspect(op.get_bind()).get_columns("tasks")
    for column in columns:
        if column["name"] == "status":
            return column["type"]
    raise RuntimeError("The tasks.status column does not exist.")


def upgrade():
    # Older databases declared this column BOOLEAN even though they store
    # textual values such as TODO, IN_PROGRESS, and DONE.
    if isinstance(_status_type(), sa.Boolean):
        with op.batch_alter_table("tasks") as batch_op:
            batch_op.alter_column(
                "status",
                existing_type=sa.Boolean(),
                type_=sa.String(length=20),
                existing_nullable=False,
                nullable=False,
            )


def downgrade():
    if isinstance(_status_type(), sa.String):
        with op.batch_alter_table("tasks") as batch_op:
            batch_op.alter_column(
                "status",
                existing_type=sa.String(length=20),
                type_=sa.Boolean(),
                existing_nullable=False,
                nullable=False,
            )
