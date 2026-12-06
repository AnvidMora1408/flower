"""
Shared test fixtures
"""

from collections.abc import Iterator
from pathlib import Path

import pytest

from app.config import get_settings
from app.database import get_engine


@pytest.fixture(autouse=True)
def isolated_settings(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> Iterator[None]:
    """
    Give every test its own data folder and a throwaway cookie key
    """
    monkeypatch.setenv("FLOWER_DATA_PATH", str(tmp_path))
    monkeypatch.setenv("FLOWER_COOKIES_KEY", "test-key")
    get_settings.cache_clear()
    get_engine.cache_clear()
    yield
    get_settings.cache_clear()
    get_engine.cache_clear()
