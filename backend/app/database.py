"""Database configuration and async engine setup.

This module creates an async SQLAlchemy engine and a sessionmaker that can be
used throughout the application.  The connection URL is read from the
``DATABASE_URL`` environment variable (or ``.env`` file).  The engine is
configured for PostgreSQL using the asyncpg driver.

The ``get_session`` async generator yields a database session that is
automatically closed after use.  It can be injected into FastAPI path
operations via the ``Depends`` mechanism.
"""

from __future__ import annotations

import os
from typing import AsyncGenerator

from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase

# Load environment variables from .env if present
try:  # pragma: no cover - environment loading is trivial
    from dotenv import load_dotenv

    load_dotenv()
except Exception:  # pragma: no cover - dotenv may not be installed
    pass

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+asyncpg://postgres:postgres@localhost:5432/office_db")

# Create async engine
engine = create_async_engine(DATABASE_URL, echo=False, future=True)

# Create a sessionmaker that returns AsyncSession instances
async_session = async_sessionmaker(bind=engine, class_=AsyncSession, expire_on_commit=False)


async def get_session() -> AsyncGenerator[AsyncSession, None]:
    """Yield an async database session.

    Usage in FastAPI:

    .. code-block:: python

        from fastapi import Depends
        from .database import get_session

        @app.get("/items/")
        async def read_items(session: AsyncSession = Depends(get_session)):
            ...
    """
    async with async_session() as session:
        yield session


class Base(DeclarativeBase):
    """Base class for all ORM models.

    Subclassing :class:`sqlalchemy.orm.DeclarativeBase` gives us a clean
    declarative mapping without the legacy ``declarative_base`` function.
    """

# Create tables helper
async def init_models() -> None:
    """Create all tables defined in the ORM models.

    This function can be called at application startup to ensure the
    database schema is up‑to‑date.
    """
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

# Expose engine for migrations or other utilities
__all__ = ["engine", "async_session", "get_session", "Base", "init_models"]
