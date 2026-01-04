"""empty message

Revision ID: 16934d0693d5
Revises: 088805e1863e
Create Date: 2026-01-03 17:56:32.473756

"""

from typing import Sequence, Union

# revision identifiers, used by Alembic.
revision: str = "16934d0693d5"
down_revision: Union[str, Sequence[str], None] = "088805e1863e"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
