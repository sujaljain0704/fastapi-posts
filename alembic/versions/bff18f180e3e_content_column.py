"""content_column

Revision ID: bff18f180e3e
Revises: 775dd9168948
Create Date: 2025-11-01 01:00:55.113985

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'bff18f180e3e'
down_revision: Union[str, Sequence[str], None] = '775dd9168948'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column("Posts",sa.Column("Content",sa.String,nullable=False))
    pass


def downgrade() -> None:
    op.drop_column("Posts","Content")
    pass
