"""Async SQLAlchemy engine and session management with RLS support."""

from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager
from uuid import UUID

from sqlalchemy import text
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)
from sqlalchemy.orm import DeclarativeBase

from src.core.config import get_settings

settings = get_settings()

engine = create_async_engine(
    settings.async_database_url,
    echo=settings.debug,
    pool_pre_ping=True,
    pool_size=10,
    max_overflow=20,
)

AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autoflush=False,
    autocommit=False,
)


class Base(DeclarativeBase):
    """Base class for all SQLAlchemy models."""
    pass


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    """FastAPI dependency that yields a database session."""
    async with AsyncSessionLocal() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise


@asynccontextmanager
async def get_db_session_with_rls(
    tenant_id: UUID,
    user_id: UUID | None = None,
) -> AsyncGenerator[AsyncSession, None]:
    """
    Yield a session with PostgreSQL RLS context variables set.
    This is the preferred way to obtain a session inside application services.
    """
    async with AsyncSessionLocal() as session:
        try:
            # Set RLS context for the current transaction
            await session.execute(
                text("SELECT set_config('app.current_tenant', :tenant_id, true)"),
                {"tenant_id": str(tenant_id)},
            )
            if user_id:
                await session.execute(
                    text("SELECT set_config('app.current_user', :user_id, true)"),
                    {"user_id": str(user_id)},
                )
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
