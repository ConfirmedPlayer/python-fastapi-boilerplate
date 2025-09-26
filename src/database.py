from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

from core.env import env

engine = create_async_engine(
    str(env.DATABASE_URL),
    echo=env.DEBUG,
    pool_size=env.POOL_SIZE,
    max_overflow=env.MAX_OVERFLOW,
)

SessionLocal = async_sessionmaker(
    engine, autoflush=False, expire_on_commit=False
)
