"""add user table

Revision ID: d64f15020a74
Revises: bff18f180e3e
Create Date: 2025-11-01 01:09:15.990239

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'd64f15020a74'
down_revision: Union[str, Sequence[str], None] = 'bff18f180e3e'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table("User",sa.Column("id",sa.Integer(),nullable=False),
                    sa.Column("email",sa.String(),nullable=False,unique=True),
                    sa.Column("password",sa.String(),nullable=False),
                    sa.Column("created_at",sa.TIMESTAMP(timezone=True),server_default=sa.text('now()'),nullable=False),
                    sa.PrimaryKeyConstraint("id")
                    
                    )
    pass


def downgrade() -> None:
    op.drop_table("User")
    pass
