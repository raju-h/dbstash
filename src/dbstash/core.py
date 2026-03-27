"""Core stash service for dbstash.

StashService is the framework-agnostic engine that handles
creating, restoring, listing, and deleting database snapshots.
"""

from __future__ import annotations

from pathlib import Path
from typing import Optional

from dbstash.models import Stash


class StashService:
    """Manages database snapshots in the .dbstash directory.

    Args:
        stash_dir: Path to the .dbstash directory.
        db_path: Path to the SQLite database file.
    """

    def __init__(self, stash_dir: Path, db_path: Path) -> None:
        """Initialize the stash service.

        Args:
            stash_dir: Path to the .dbstash directory.
            db_path: Path to the SQLite database file.
        """
        self.stash_dir = stash_dir
        self.db_path = db_path

    def create(
        self,
        name: str,
        note: Optional[str] = None,
        encrypt: bool = False,
    ) -> Stash:
        """Create a new database snapshot.

        Args:
            name: Human-readable name for the stash.
            note: Optional description.
            encrypt: Whether to encrypt the snapshot.

        Returns:
            The created Stash object.

        Raises:
            StashExistsError: If a stash with this name already exists.
            DatabaseNotFoundError: If the database file does not exist.
        """
        raise NotImplementedError

    def restore(self, name: str) -> Stash:
        """Restore a database from a snapshot.

        Args:
            name: Name of the stash to restore.

        Returns:
            The restored Stash object.

        Raises:
            StashNotFoundError: If the stash does not exist.
        """
        raise NotImplementedError

    def list_stashes(self) -> list[Stash]:
        """List all saved stashes.

        Returns:
            List of Stash objects sorted by creation time.
        """
        raise NotImplementedError

    def delete(self, name: str) -> Stash:
        """Delete a stash by name.

        Args:
            name: Name of the stash to delete.

        Returns:
            The deleted Stash object.

        Raises:
            StashNotFoundError: If the stash does not exist.
            StashLockedError: If the stash is locked.
        """
        raise NotImplementedError

    def get(self, name: str) -> Optional[Stash]:
        """Get a stash by name.

        Args:
            name: Name of the stash.

        Returns:
            The Stash object, or None if not found.
        """
        raise NotImplementedError

    def lock(self, name: str) -> Stash:
        """Lock a stash to prevent deletion.

        Args:
            name: Name of the stash to lock.

        Returns:
            The updated Stash object.

        Raises:
            StashNotFoundError: If the stash does not exist.
        """
        raise NotImplementedError

    def unlock(self, name: str) -> Stash:
        """Unlock a stash to allow deletion.

        Args:
            name: Name of the stash to unlock.

        Returns:
            The updated Stash object.

        Raises:
            StashNotFoundError: If the stash does not exist.
        """
        raise NotImplementedError

    def _load_metadata(self) -> list[dict[str, object]]:
        """Load stash metadata from stashes.json.

        Returns:
            List of stash dictionaries.
        """
        raise NotImplementedError

    def _save_metadata(self, stashes: list[dict[str, object]]) -> None:
        """Save stash metadata to stashes.json with atomic write.

        Args:
            stashes: List of stash dictionaries to persist.
        """
        raise NotImplementedError

    def _is_wal_mode(self) -> bool:
        """Check if the database is in WAL journal mode.

        Returns:
            True if WAL mode is active.
        """
        raise NotImplementedError

    def _backup_database(self, dest: Path) -> None:
        """Copy the database to the destination path.

        Uses Connection.backup() for WAL-mode databases,
        shutil.copy2() otherwise.

        Args:
            dest: Destination path for the backup.
        """
        raise NotImplementedError
