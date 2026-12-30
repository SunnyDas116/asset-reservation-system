"""Enable btree gist extension

Revision ID: 50ab98615208
Revises: bea5901f93cf
Create Date: 2026-12-30 13:35:51.237739

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '50ab98615208'
down_revision: Union[str, Sequence[str], None] = 'bea5901f93cf'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.execute("CREATE EXTENSION IF NOT EXISTS btree_gist")


def downgrade() -> None:
    """Downgrade schema."""
    pass
