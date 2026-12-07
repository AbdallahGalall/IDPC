
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from app.Core.config import settings


# Database Engine
engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True,
)


# Database Session Factory
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
)


# Base class for all ORM models
class Base(DeclarativeBase):
    pass
