"""Add spice level to recipes

Revision ID: e684252a48f1
Revises: a3c4bb9c2744
Create Date: 2026-12-07 14:37:40.865846

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'e684252a48f1'
down_revision = 'a3c4bb9c2744'
branch_labels = None
depends_on = None


def upgrade():
    with op.batch_alter_table('recipes', schema=None) as batch_op:
        batch_op.add_column(sa.Column('spice', sa.Integer(), nullable=True))
        batch_op.create_check_constraint(
            'check_spice_range',
            'spice BETWEEN 1 AND 5'
        )


def downgrade():
    with op.batch_alter_table('recipes', schema=None) as batch_op:
        batch_op.drop_constraint('check_spice_range', type_='check')
        batch_op.drop_column('spice')