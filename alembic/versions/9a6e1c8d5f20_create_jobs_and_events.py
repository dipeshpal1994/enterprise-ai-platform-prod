"""create jobs and events

Revision ID: 9a6e1c8d5f20
Revises: 8d1f0b2c4a63
Create Date: 2026-07-18 00:00:00.000000+00:00
"""

from __future__ import annotations

import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

from alembic import op

revision = "9a6e1c8d5f20"
down_revision = "8d1f0b2c4a63"
branch_labels = None
depends_on = None


job_type = postgresql.ENUM(
    "DOCUMENT_INGESTION",
    "EMBEDDING_GENERATION",
    "RAG_QUERY",
    name="job_type",
    create_type=False,
)
job_status = postgresql.ENUM(
    "PENDING",
    "RUNNING",
    "SUCCEEDED",
    "FAILED",
    name="job_status",
    create_type=False,
)
event_type = postgresql.ENUM(
    "DOCUMENT_INDEXED",
    "JOB_CREATED",
    "JOB_SUCCEEDED",
    "JOB_FAILED",
    name="event_type",
    create_type=False,
)


def upgrade() -> None:
    """Apply the schema changes."""

    job_type.create(op.get_bind(), checkfirst=True)
    job_status.create(op.get_bind(), checkfirst=True)
    event_type.create(op.get_bind(), checkfirst=True)

    op.create_table(
        "background_jobs",
        sa.Column("job_type", job_type, nullable=False),
        sa.Column("status", job_status, server_default="PENDING", nullable=False),
        sa.Column("project_id", sa.Integer(), nullable=True),
        sa.Column("payload", sa.JSON(), nullable=False),
        sa.Column("result", sa.JSON(), nullable=True),
        sa.Column("error_message", sa.Text(), nullable=True),
        sa.Column("attempts", sa.Integer(), server_default="0", nullable=False),
        sa.Column("correlation_id", sa.String(length=255), nullable=True),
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
            name=op.f("fk_background_jobs_project_id_ai_projects"),
            ondelete="CASCADE",
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_background_jobs")),
    )
    op.create_index(
        op.f("ix_background_jobs_correlation_id"),
        "background_jobs",
        ["correlation_id"],
        unique=False,
    )
    op.create_index(op.f("ix_background_jobs_id"), "background_jobs", ["id"], unique=False)
    op.create_index(
        op.f("ix_background_jobs_job_type"), "background_jobs", ["job_type"], unique=False
    )
    op.create_index(
        op.f("ix_background_jobs_project_id"), "background_jobs", ["project_id"], unique=False
    )
    op.create_index(op.f("ix_background_jobs_status"), "background_jobs", ["status"], unique=False)

    op.create_table(
        "platform_events",
        sa.Column("event_type", event_type, nullable=False),
        sa.Column("topic", sa.String(length=255), nullable=False),
        sa.Column("aggregate_id", sa.String(length=255), nullable=False),
        sa.Column("payload", sa.JSON(), nullable=False),
        sa.Column("processed", sa.Boolean(), server_default=sa.text("false"), nullable=False),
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
        sa.PrimaryKeyConstraint("id", name=op.f("pk_platform_events")),
    )
    op.create_index(
        op.f("ix_platform_events_aggregate_id"), "platform_events", ["aggregate_id"], unique=False
    )
    op.create_index(
        op.f("ix_platform_events_event_type"), "platform_events", ["event_type"], unique=False
    )
    op.create_index(op.f("ix_platform_events_id"), "platform_events", ["id"], unique=False)
    op.create_index(op.f("ix_platform_events_topic"), "platform_events", ["topic"], unique=False)


def downgrade() -> None:
    """Revert the schema changes."""

    op.drop_index(op.f("ix_platform_events_topic"), table_name="platform_events")
    op.drop_index(op.f("ix_platform_events_id"), table_name="platform_events")
    op.drop_index(op.f("ix_platform_events_event_type"), table_name="platform_events")
    op.drop_index(op.f("ix_platform_events_aggregate_id"), table_name="platform_events")
    op.drop_table("platform_events")
    op.drop_index(op.f("ix_background_jobs_status"), table_name="background_jobs")
    op.drop_index(op.f("ix_background_jobs_project_id"), table_name="background_jobs")
    op.drop_index(op.f("ix_background_jobs_job_type"), table_name="background_jobs")
    op.drop_index(op.f("ix_background_jobs_id"), table_name="background_jobs")
    op.drop_index(op.f("ix_background_jobs_correlation_id"), table_name="background_jobs")
    op.drop_table("background_jobs")
    event_type.drop(op.get_bind(), checkfirst=True)
    job_status.drop(op.get_bind(), checkfirst=True)
    job_type.drop(op.get_bind(), checkfirst=True)
