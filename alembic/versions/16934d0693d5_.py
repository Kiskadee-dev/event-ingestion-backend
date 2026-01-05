"""Added error_reason and processed_at to Events

Revision ID: 16934d0693d5
Revises: 088805e1863e
Create Date: 2026-01-03 17:56:32.473756

"""

from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql
# revision identifiers, used by Alembic.
revision: str = "16934d0693d5"
down_revision: Union[str, Sequence[str], None] = "088805e1863e"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column("events", sa.Column("error_reason", postgresql.JSONB(astext_type=sa.Text()), nullable=True))
    op.add_column(
        "events", sa.Column("processed_at", sa.DateTime(timezone=True), nullable=True)
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("events", "error_reason")
    op.drop_column("events", "processed_at")
