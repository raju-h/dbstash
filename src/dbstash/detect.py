"""Framework auto-detection for dbstash.

Detects Django, Flask, and FastAPI projects by looking for
known configuration files and extracting SQLite database paths.
"""

from __future__ import annotations

from pathlib import Path
from typing import Optional


def detect_framework(project_root: Path) -> Optional[str]:
    """Detect which Python framework is in use.

    Args:
        project_root: Root directory of the project.

    Returns:
        Framework name ("django", "flask", "fastapi") or None.
    """
    raise NotImplementedError


def detect_django_db(project_root: Path) -> Optional[Path]:
    """Extract SQLite database path from Django settings.

    Args:
        project_root: Root directory of the Django project.

    Returns:
        Path to the SQLite database, or None if not found.
    """
    raise NotImplementedError


def detect_flask_db(project_root: Path) -> Optional[Path]:
    """Extract SQLite database path from Flask configuration.

    Args:
        project_root: Root directory of the Flask project.

    Returns:
        Path to the SQLite database, or None if not found.
    """
    raise NotImplementedError


def detect_fastapi_db(project_root: Path) -> Optional[Path]:
    """Extract SQLite database path from FastAPI configuration.

    Args:
        project_root: Root directory of the FastAPI project.

    Returns:
        Path to the SQLite database, or None if not found.
    """
    raise NotImplementedError


def detect_db_path(project_root: Path) -> Optional[Path]:
    """Auto-detect the SQLite database path for any supported framework.

    Tries each framework detector in order. Returns None if no
    database is found (caller should fall back to --db flag or config).

    Args:
        project_root: Root directory of the project.

    Returns:
        Path to the SQLite database, or None.
    """
    raise NotImplementedError
