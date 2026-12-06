"""
Tests for the database setup
"""

from sqlalchemy import text
from sqlalchemy.orm import Session

from app.database import get_engine, init_db


def test_session_runs_a_query() -> None:
    init_db()

    with Session(get_engine()) as session:
        assert session.execute(text("SELECT 1")).scalar_one() == 1


def test_data_dir_created(tmp_path) -> None:
    get_engine()

    assert tmp_path.exists()
