"""create

Revision ID: fa8fedaeca26
Revises: 46b2fb6a54cd
Create Date: 2025-11-01 23:14:24.619552

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'fa8fedaeca26'
down_revision: Union[str, Sequence[str], None] = '46b2fb6a54cd'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column("Posts",sa.Column("owner_id",sa.Integer(),nullable =False))
    op.create_foreign_key("post_user_fk",source_table="Posts",referent_table="User",local_cols=["owner_id"],remote_cols=["id"],ondelete="CASCADE")
    pass


def downgrade() -> None:
    op.drop_constraint("post_user_fk",table_name="Posts",type_='foreignkey')
    op.drop_column("Posts","owner_id")
    pass
