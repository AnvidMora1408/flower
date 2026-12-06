"""
Database engine
"""

from collections.abc import Iterator
from functools import lru_cache

from sqlalchemy import Engine, create_engine
from sqlalchemy.orm import DeclarativeBase, Session

from app.config import get_settings

DATABASE_FILENAME = "flower.db"


class Base(DeclarativeBase):
    """
    Base class from wich every ORM model inherits from
    """


@lru_cache
def get_engine() -> Engine:
    """
    Builds the SQLite Engine
    """
    data_path = get_settings().data_path
    data_path.mkdir(parents=True, exist_ok=True)
    return create_engine(
        f"sqlite:///{data_path / DATABASE_FILENAME}",
        connect_args={
            "check_same_thread": False
        },  # FastAPI runs sync endpoints in a thread pool and sqlite blocks cross-thread use by default. By setting "check_same_thread" to false this protection is removed
    )


def get_session() -> Iterator[Session]:
    """
    Yields one session per request and closes it when the request ends
    """
    with Session(get_engine()) as session:
        yield session


def init_db() -> None:
    """
    Creates any missing tables for the models imported so far
    """
    Base.metadata.create_all(get_engine())
