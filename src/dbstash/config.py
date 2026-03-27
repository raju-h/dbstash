"""Configuration reader for dbstash."""

from __future__ import annotations

from pathlib import Path
from typing import Optional


DBSTASH_DIR_NAME = ".dbstash"
METADATA_FILE = "stashes.json"
METADATA_BACKUP = "stashes.json.bak"
CONFIG_FILE = ".dbstash.toml"


class Config:
    """Reads and provides dbstash configuration.

    Configuration sources (in priority order):
    1. CLI flags (--db, --dir)
    2. .dbstash.toml in project root
    3. Framework auto-detection
    """

    def __init__(
        self,
        project_root: Optional[Path] = None,
        db_path: Optional[Path] = None,
    ) -> None:
        """Initialize configuration.

        Args:
            project_root: Root directory of the project. Defaults to cwd.
            db_path: Explicit path to the SQLite database.
        """
        self.project_root = project_root or Path.cwd()
        self.db_path = db_path
        self.stash_dir = self.project_root / DBSTASH_DIR_NAME

    def load(self) -> None:
        """Load configuration from .dbstash.toml if it exists."""
        raise NotImplementedError

    def get_db_path(self) -> Path:
        """Resolve the database path from config, detection, or CLI flag.

        Returns:
            Resolved path to the SQLite database.

        Raises:
            ConfigError: If no database path can be determined.
        """
        raise NotImplementedError

    def ensure_stash_dir(self) -> Path:
        """Create the .dbstash directory if it does not exist.

        Returns:
            Path to the .dbstash directory.
        """
        raise NotImplementedError
