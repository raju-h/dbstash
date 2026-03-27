"""pytest plugin for dbstash.

Provides fixtures that restore a database stash before tests,
enabling reproducible database state in test suites.
"""

from __future__ import annotations

from pathlib import Path
from typing import Generator

import pytest


@pytest.fixture()
def dbstash_restore(tmp_path: Path) -> Generator[Path, None, None]:
    """Fixture that restores a dbstash snapshot for testing.

    Yields the path to the restored database file.
    Clean up happens automatically after the test.

    Args:
        tmp_path: pytest temporary directory fixture.

    Yields:
        Path to the restored database.
    """
    raise NotImplementedError
