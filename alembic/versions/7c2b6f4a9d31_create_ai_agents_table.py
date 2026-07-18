"""create ai agents table

Revision ID: 7c2b6f4a9d31
Revises: 41ab0c3fa746
Create Date: 2026-07-18 00:00:00.000000+00:00
"""

from __future__ import annotations

import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

from alembic import op

# Revision identifiers, used by Alembic.
revision = "7c2b6f4a9d31"
down_revision = "41ab0c3fa746"
branch_labels = None
depends_on = None


agent_type = postgresql.ENUM(
    "ASSISTANT",
    "RAG",
    "SQL",
    "TOOL",
    "SUPERVISOR",
    name="agent_type",
    create_type=False,
)

agent_status = postgresql.ENUM(
    "DRAFT",
    "ACTIVE",
    "DISABLED",
    "ARCHIVED",
    name="agent_status",
    create_type=False,
)


def upgrade() -> None:
    """Apply the schema changes for this migration."""

    agent_type.create(op.get_bind(), checkfirst=True)
    agent_status.create(op.get_bind(), checkfirst=True)

    op.create_table(
        "ai_agents",
        sa.Column("name", sa.String(length=255), nullable=False),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column(
            "agent_type",
            agent_type,
            server_default="ASSISTANT",
            nullable=False,
        ),
        sa.Column(
            "status",
            agent_status,
            server_default="DRAFT",
            nullable=False,
        ),
        sa.Column("system_prompt", sa.Text(), nullable=True),
        sa.Column(
            "configuration",
            sa.JSON(),
            server_default=sa.text("'{}'::json"),
            nullable=False,
        ),
        sa.Column("project_id", sa.Integer(), nullable=False),
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.ForeignKeyConstraint(
            ["project_id"],
            ["ai_projects.id"],
            name=op.f("fk_ai_agents_project_id_ai_projects"),
            ondelete="CASCADE",
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_ai_agents")),
    )
    op.create_index(op.f("ix_ai_agents_id"), "ai_agents", ["id"], unique=False)
    op.create_index(op.f("ix_ai_agents_name"), "ai_agents", ["name"], unique=False)
    op.create_index(op.f("ix_ai_agents_project_id"), "ai_agents", ["project_id"], unique=False)


def downgrade() -> None:
    """Revert the schema changes for this migration."""

    op.drop_index(op.f("ix_ai_agents_project_id"), table_name="ai_agents")
    op.drop_index(op.f("ix_ai_agents_name"), table_name="ai_agents")
    op.drop_index(op.f("ix_ai_agents_id"), table_name="ai_agents")
    op.drop_table("ai_agents")

    agent_status.drop(op.get_bind(), checkfirst=True)
    agent_type.drop(op.get_bind(), checkfirst=True)
