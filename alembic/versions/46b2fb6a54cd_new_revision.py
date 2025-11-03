"""new_revision

Revision ID: 46b2fb6a54cd
Revises: cb9ba7250b1a
Create Date: 2025-11-01 22:48:03.514287

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '46b2fb6a54cd'
down_revision: Union[str, Sequence[str], None] = 'd64f15020a74'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column("Posts",sa.Column("time",sa.Integer,nullable=False))
    pass


def downgrade() -> None:
    op.drop_column("Posts","t")
    pass
