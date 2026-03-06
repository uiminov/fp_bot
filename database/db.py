from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase

from config import Config


class Base(DeclarativeBase):
    pass


# Ленивая инициализация engine (создается при первом использовании)
engine = None
async_session = None


def _init_engine():
    """Инициализация engine при наличии DATABASE_URL"""
    global engine, async_session
    
    if not Config.DATABASE_URL:
        raise ValueError(
            "DATABASE_URL is not set! "
            "Create .env file with DATABASE_URL=postgresql+asyncpg://user:pass@host:5432/dbname"
        )
    
    if engine is None:
        engine = create_async_engine(
            Config.DATABASE_URL,
            echo=False,
            pool_pre_ping=True
        )
        async_session = async_sessionmaker(
            engine,
            class_=AsyncSession,
            expire_on_commit=False
        )


async def init_db():
    """Создание всех таблиц в базе данных"""
    _init_engine()
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


async def get_session() -> AsyncSession:
    """Получение сессии базы данных"""
    _init_engine()
    async with async_session() as session:
        yield session
