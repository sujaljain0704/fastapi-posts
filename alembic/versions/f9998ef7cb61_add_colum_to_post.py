"""add_colum_to_post

Revision ID: f9998ef7cb61
Revises: fa8fedaeca26
Create Date: 2025-11-01 23:31:27.506365

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'f9998ef7cb61'
down_revision: Union[str, Sequence[str], None] = 'fa8fedaeca26'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
   op.add_column("Posts" ,sa. Column("published" ,sa.Boolean(), nullable=False))
   op.add_column( "Posts" ,sa.Column('created at',sa.TIMESTAMP(timezone=True) ,server_default=sa.text('NOW()'),nullable=False))
   pass


def downgrade() -> None:
   op.drop_column("Posts","published")
   op.drop_column("Posts","created_at")
   pass
