"""add user role

Revision ID: bfeefb65127e
Revises: 368ec4f98ba4
Create Date: 2026-07-11 10:31:12.289506+00:00
"""

from __future__ import annotations

import sqlalchemy as sa

from alembic import op

# Revision identifiers, used by Alembic.
revision = "bfeefb65127e"
down_revision = "368ec4f98ba4"
branch_labels = None
depends_on = None


user_role = sa.Enum(
    "USER",
    "ADMIN",
    "SUPERUSER",
    name="user_role",
)


def upgrade() -> None:
    """Apply the schema changes."""

    # Create PostgreSQL enum type
    user_role.create(op.get_bind(), checkfirst=True)

    # Add column using the newly created enum
    op.add_column(
        "users",
        sa.Column(
            "role",
            user_role,
            nullable=False,
            server_default="USER",
        ),
    )


def downgrade() -> None:
    """Revert the schema changes."""

    op.drop_column("users", "role")

    user_role.drop(op.get_bind(), checkfirst=True)
