"""initial tables

Revision ID: 001
Revises:
Create Date: 2024-01-01
"""
from alembic import op
import sqlalchemy as sa

revision = "001"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "inventory_items",
        sa.Column("item_id", sa.Integer(), primary_key=True, autoincrement=True),
        sa.Column("sku", sa.String(50), unique=True, nullable=False, index=True),
        sa.Column("name", sa.String(200), nullable=False),
        sa.Column("category", sa.String(100), nullable=False, index=True),
        sa.Column("warehouse", sa.String(100), nullable=False, index=True),
        sa.Column("quantity_on_hand", sa.Integer(), nullable=False, default=0),
        sa.Column("reorder_threshold", sa.Integer(), nullable=False, default=10),
        sa.Column("last_updated", sa.DateTime(), nullable=False),
    )

    op.create_table(
        "inventory_transactions",
        sa.Column("id", sa.Integer(), primary_key=True, autoincrement=True),
        sa.Column("sku", sa.String(50), nullable=False, index=True),
        sa.Column("warehouse", sa.String(100), nullable=False),
        sa.Column(
            "transaction_type",
            sa.Enum("restock", "sale", "adjustment", name="transactiontype"),
            nullable=False,
        ),
        sa.Column("quantity", sa.Integer(), nullable=False),
        sa.Column("timestamp", sa.DateTime(), nullable=False),
        sa.Column("import_batch_id", sa.String(50), nullable=True),
    )


def downgrade() -> None:
    op.drop_table("inventory_transactions")
    op.drop_table("inventory_items")
    op.execute("DROP TYPE IF EXISTS transactiontype")
