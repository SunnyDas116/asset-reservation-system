"""Add reservation overlap constraint

Revision ID: e959b86848a6
Revises: 50ab98615208
Create Date: 2026-12-30 13:58:41.310808

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'e959b86848a6'
down_revision: Union[str, Sequence[str], None] = '50ab98615208'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.execute("""
        ALTER TABLE reservations
        ADD CONSTRAINT ex_reservations_no_overlap
        EXCLUDE USING GIST (
            asset_id WITH =,
            tstzrange(start_time, end_time, '[)') WITH &&
        )
        WHERE (status IN ('pending', 'confirmed'));
    """)


def downgrade() -> None:
    op.drop_constraint(
        "ex_reservations_no_overlap",
        "reservations",
        type_="exclude"
    )