"""create posts table

Revision ID: 775dd9168948
Revises: 
Create Date: 2025-10-17 23:35:24.568855

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '775dd9168948'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table("Posts",sa.Column("id",sa.Integer(),nullable =False,primary_key=True),sa.Column("Title",sa.String,nullable=False))
    pass


def downgrade() -> None:
   op.drop_table("Posts")
pass
