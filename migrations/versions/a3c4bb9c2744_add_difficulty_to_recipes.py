"""Add difficulty to recipes

Revision ID: a3c4bb9c2744
Revises: 5ac834b59220
Create Date: 2026-12-07 09:34:15.575261

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'a3c4bb9c2744'
down_revision = '5ac834b59220'
branch_labels = None
depends_on = None


def upgrade():
    with op.batch_alter_table('recipes', schema=None) as batch_op:
        batch_op.add_column(
            sa.Column('difficulty', sa.String(length=20), nullable=True)
        )


def downgrade():
    with op.batch_alter_table('recipes', schema=None) as batch_op:
        batch_op.drop_column('difficulty')