"""initial

Revision ID: 0001_initial
Revises: 
Create Date: 2026-02-17

"""

from alembic import op
import sqlalchemy as sa

revision = "0001_initial"
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    op.create_table(
        "organizations",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("name", sa.String(), unique=True),
        sa.Column("subscription_status", sa.String(), server_default="active"),
    )
    op.create_table(
        "users",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("email", sa.String(), unique=True),
        sa.Column("hashed_password", sa.String()),
        sa.Column("role", sa.String()),
        sa.Column("organization_id", sa.Integer(), sa.ForeignKey("organizations.id")),
    )
    op.create_table(
        "sites",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("name", sa.String()),
        sa.Column("capacity_mw", sa.Float()),
        sa.Column("annual_revenue", sa.Float()),
        sa.Column("annual_kwh", sa.Float()),
        sa.Column("organization_id", sa.Integer(), sa.ForeignKey("organizations.id")),
    )

def downgrade():
    op.drop_table("sites")
    op.drop_table("users")
    op.drop_table("organizations")
