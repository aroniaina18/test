

from typing import AsyncGenerator, Generator
from sqlalchemy import create_engine
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import sessionmaker, DeclarativeBase, Session

from ..config.settings import settings

ASYNC_DATABASE_URL = settings.DATABASE_URL
SYNC_DATABASE_URL = ASYNC_DATABASE_URL.replace("postgresql+asyncpg://", "postgresql://")


async_engine = create_async_engine(
    ASYNC_DATABASE_URL,
    echo=False,
    future=True
)

AsyncSessionLocal = async_sessionmaker(
    bind=async_engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autocommit=False,
    autoflush=False
)

async def get_async_db_session() -> AsyncGenerator[AsyncSession, None]:
    """
    Async generator to inject or use an asynchronous database session.
    """
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()


sync_engine = create_engine(
    SYNC_DATABASE_URL,
    echo=False,
    future=True
)

SyncSessionLocal = sessionmaker(
    bind=sync_engine,
    autocommit=False,
    autoflush=False
)

def get_sync_db_session() -> Generator[Session, None, None]:
    """
    Sync generator to inject or use a synchronous database session.
    """
    db = SyncSessionLocal()
    try:
        yield db
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()

class Base(DeclarativeBase):
    """
    Shared declarative base class.
    All infrastructure models must inherit from this class,
    regardless of whether they are queried synchronously or asynchronously.
    """
    pass