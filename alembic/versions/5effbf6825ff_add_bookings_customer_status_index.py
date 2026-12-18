"""add bookings customer status index

Revision ID: 5effbf6825ff
Revises: a30e89ccd385
Create Date: 2026-12-18 10:46:28.643797

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '5effbf6825ff'
down_revision: Union[str, Sequence[str], None] = 'a30e89ccd385'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
