"""
Shared pytest fixtures.
"""

from __future__ import annotations

import asyncio
from collections.abc import AsyncGenerator

import pytest
import pytest_asyncio
from httpx import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from app.core.enums import AgentType
from app.core.security.hashing import password_hasher
from app.core.security.jwt import jwt_manager
from app.core.security.roles import UserRole
from app.db.base import Base
from app.db.session import get_db_session
from app.main import app
from app.repositories import (
    AgentRepository,
    DocumentRepository,
    ProjectRepository,
    UserRepository,
)

TEST_DATABASE_URL = "postgresql+psycopg://postgres:postgres@localhost:5433/enterprise_ai_test"

engine = create_async_engine(
    TEST_DATABASE_URL,
    future=True,
)

TestingSessionLocal = async_sessionmaker(
    engine,
    expire_on_commit=False,
)


@pytest.fixture(scope="session")
def event_loop():
    """
    Create the asyncio event loop.
    """
    loop = asyncio.new_event_loop()
    yield loop
    loop.close()


@pytest_asyncio.fixture
async def db_session() -> AsyncGenerator[AsyncSession, None]:
    """
    Database session.
    """

    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)

    async with TestingSessionLocal() as session:
        yield session

    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.drop_all)


async def override_db_session() -> AsyncGenerator[AsyncSession, None]:
    """
    Override the application's DB dependency.
    """

    async with TestingSessionLocal() as session:
        yield session


@pytest_asyncio.fixture
async def client(
    db_session: AsyncSession,
) -> AsyncGenerator[AsyncClient, None]:
    """
    Async HTTP client.
    """

    app.dependency_overrides[get_db_session] = override_db_session

    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test",
    ) as client:
        yield client

    app.dependency_overrides.clear()


@pytest_asyncio.fixture
async def test_user(
    db_session: AsyncSession,
):
    """
    Create a test user.
    """

    repository = UserRepository(db_session)

    return await repository.create(
        email="user@example.com",
        hashed_password=password_hasher.hash(
            "Password123!",
        ),
        full_name="Test User",
    )


@pytest_asyncio.fixture
async def other_user(
    db_session: AsyncSession,
):
    """
    Create a second regular test user.
    """

    repository = UserRepository(db_session)

    return await repository.create(
        email="other@example.com",
        hashed_password=password_hasher.hash(
            "Password123!",
        ),
        full_name="Other User",
    )


@pytest_asyncio.fixture
async def test_admin_user(
    db_session: AsyncSession,
):
    """
    Create an administrator test user.
    """

    repository = UserRepository(db_session)

    return await repository.create(
        email="admin@example.com",
        hashed_password=password_hasher.hash(
            "Password123!",
        ),
        full_name="Admin User",
        role=UserRole.ADMIN,
    )


@pytest.fixture
def access_token(
    test_user,
) -> str:
    """
    Generate a JWT access token.
    """

    return jwt_manager.create_access_token(
        subject=str(test_user.id),
    )


@pytest.fixture
def admin_access_token(
    test_admin_user,
) -> str:
    """
    Generate a JWT access token for an administrator.
    """

    return jwt_manager.create_access_token(
        subject=str(test_admin_user.id),
    )


@pytest.fixture
def other_access_token(
    other_user,
) -> str:
    """
    Generate a JWT access token for the second regular user.
    """

    return jwt_manager.create_access_token(
        subject=str(other_user.id),
    )


@pytest_asyncio.fixture
async def test_project(
    db_session: AsyncSession,
    test_user,
):
    """
    Create a test project.
    """

    repository = ProjectRepository(db_session)

    return await repository.create(
        owner_id=test_user.id,
        name="Test Project",
        description="Repository Fixture",
    )


@pytest_asyncio.fixture
async def test_agent(
    db_session: AsyncSession,
    test_project,
):
    """
    Create a test agent.
    """

    repository = AgentRepository(db_session)

    return await repository.create(
        project_id=test_project.id,
        name="Test Agent",
        description="Agent Fixture",
        agent_type=AgentType.ASSISTANT,
        system_prompt="You are a test assistant.",
        configuration={},
    )


@pytest_asyncio.fixture
async def test_document(
    db_session: AsyncSession,
    test_project,
):
    """
    Create a test document.
    """

    repository = DocumentRepository(db_session)

    return await repository.create(
        project_id=test_project.id,
        title="Test Document",
        source="fixture",
        content="Enterprise AI platform knowledge base content.",
        status="INDEXED",
    )
