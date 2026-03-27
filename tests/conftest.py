"""Shared test fixtures for dbstash."""

from __future__ import annotations

import sqlite3
from pathlib import Path

import pytest


@pytest.fixture()
def sample_db(tmp_path: Path) -> Path:
    """Create a temporary SQLite database for testing.

    Returns:
        Path to the temporary database file.
    """
    db_path = tmp_path / "test.db"
    conn = sqlite3.connect(str(db_path))
    conn.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT)")
    conn.execute("INSERT INTO users (name) VALUES ('alice')")
    conn.execute("INSERT INTO users (name) VALUES ('bob')")
    conn.commit()
    conn.close()
    return db_path


@pytest.fixture()
def stash_dir(tmp_path: Path) -> Path:
    """Create a temporary .dbstash directory for testing.

    Returns:
        Path to the temporary .dbstash directory.
    """
    d = tmp_path / ".dbstash"
    d.mkdir()
    return d
