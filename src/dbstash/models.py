"""Data models for dbstash."""

from __future__ import annotations

import uuid
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path


@dataclass
class Stash:
    """Represents a single database snapshot.

    Attributes:
        id: Unique identifier for the stash.
        name: Human-readable name.
        db_path: Path to the original database file.
        stash_path: Path to the snapshot file in .dbstash/.
        size: Size of the snapshot in bytes.
        created_at: Timestamp when the stash was created.
        locked: Whether the stash is protected from deletion.
        note: Optional description.
        encrypted: Whether the snapshot is encrypted.
        branch: Git branch name when the stash was created, if any.
    """

    id: str = field(default_factory=lambda: uuid.uuid4().hex[:12])
    name: str = ""
    db_path: str = ""
    stash_path: str = ""
    size: int = 0
    created_at: str = field(
        default_factory=lambda: datetime.now(tz=timezone.utc).isoformat()
    )
    locked: bool = False
    note: str = ""
    encrypted: bool = False
    branch: str = ""

    def to_dict(self) -> dict[str, object]:
        """Serialize the stash to a dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "db_path": self.db_path,
            "stash_path": self.stash_path,
            "size": self.size,
            "created_at": self.created_at,
            "locked": self.locked,
            "note": self.note,
            "encrypted": self.encrypted,
            "branch": self.branch,
        }

    @classmethod
    def from_dict(cls, data: dict[str, object]) -> Stash:
        """Deserialize a stash from a dictionary."""
        return cls(
            id=str(data.get("id", "")),
            name=str(data.get("name", "")),
            db_path=str(data.get("db_path", "")),
            stash_path=str(data.get("stash_path", "")),
            size=int(data.get("size", 0)),  # type: ignore[arg-type]
            created_at=str(data.get("created_at", "")),
            locked=bool(data.get("locked", False)),
            note=str(data.get("note", "")),
            encrypted=bool(data.get("encrypted", False)),
            branch=str(data.get("branch", "")),
        )

    @property
    def stash_file(self) -> Path:
        """Return the stash path as a Path object."""
        return Path(self.stash_path)
