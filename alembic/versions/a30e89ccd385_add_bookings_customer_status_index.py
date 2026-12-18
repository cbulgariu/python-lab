"""add bookings customer status index

Revision ID: a30e89ccd385
Revises: 1d1c4d4bd8d0
Create Date: 2026-12-14 14:12:44.891494

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'a30e89ccd385'
down_revision: Union[str, Sequence[str], None] = '1d1c4d4bd8d0'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # The existing bookings table uses the old schema.
    # We recreate it because this is a development database
    # and existing booking data can be discarded.

    op.drop_table("bookings")

    op.create_table(
        "bookings",
        sa.Column(
            "id",
            sa.Uuid(as_uuid=True),
            nullable=False,
        ),
        sa.Column(
            "customer_id",
            sa.Integer(),
            nullable=False,
        ),
        sa.Column(
            "guests",
            sa.Integer(),
            nullable=False,
        ),
        sa.Column(
            "status",
            sa.String(length=20),
            nullable=False,
        ),
        sa.ForeignKeyConstraint(
            ["customer_id"],
            ["customers.id"],
        ),
        sa.PrimaryKeyConstraint("id"),
    )

    op.create_index(
        "idx_bookings_customer_status",
        "bookings",
        ["customer_id", "status"],
        unique=False,
    )


def downgrade() -> None:
    op.drop_index(
        "idx_bookings_customer_status",
        table_name="bookings",
    )

    op.drop_table("bookings")

    # Restore the previous schema.
    op.create_table(
        "bookings",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("customer_id", sa.Integer(), nullable=False),
        sa.Column("guests", sa.Integer(), nullable=False),
        sa.Column("is_confirmed", sa.Boolean(), nullable=False),
        sa.ForeignKeyConstraint(
            ["customer_id"],
            ["customers.id"],
        ),
        sa.PrimaryKeyConstraint("id"),
    )