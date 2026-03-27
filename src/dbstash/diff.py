"""Schema and data diffing for dbstash.

Uses SQLite ATTACH DATABASE to compare two databases
without any external dependencies.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass
class DiffResult:
    """Result of comparing two databases.

    Attributes:
        tables_added: Tables present in target but not in source.
        tables_removed: Tables present in source but not in target.
        tables_modified: Tables with schema or data differences.
        schema_changes: Per-table schema differences.
        row_counts: Per-table row count differences.
    """

    tables_added: list[str]
    tables_removed: list[str]
    tables_modified: list[str]
    schema_changes: dict[str, str]
    row_counts: dict[str, tuple[int, int]]


def diff_databases(source: Path, target: Path) -> DiffResult:
    """Compare two SQLite databases.

    Uses ATTACH DATABASE to compare schemas and row counts
    between the source and target databases.

    Args:
        source: Path to the source (baseline) database.
        target: Path to the target (comparison) database.

    Returns:
        DiffResult with the differences found.
    """
    raise NotImplementedError


def diff_stash_vs_current(stash_path: Path, current_db: Path) -> DiffResult:
    """Compare a stash snapshot against the current database.

    Args:
        stash_path: Path to the stash snapshot file.
        current_db: Path to the current database file.

    Returns:
        DiffResult with the differences found.
    """
    raise NotImplementedError
