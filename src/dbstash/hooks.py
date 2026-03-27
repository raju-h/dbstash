"""Git hook management for dbstash.

Installs and uninstalls a post-checkout hook that automatically
saves and restores database snapshots per git branch.
"""

from __future__ import annotations

from pathlib import Path


def install_hook(project_root: Path) -> Path:
    """Install the dbstash post-checkout git hook.

    Args:
        project_root: Root directory of the git repository.

    Returns:
        Path to the installed hook file.

    Raises:
        DbstashException: If .git directory is not found.
    """
    raise NotImplementedError


def uninstall_hook(project_root: Path) -> None:
    """Remove the dbstash post-checkout git hook.

    Args:
        project_root: Root directory of the git repository.

    Raises:
        DbstashException: If the hook file is not found.
    """
    raise NotImplementedError


def is_hook_installed(project_root: Path) -> bool:
    """Check if the dbstash git hook is installed.

    Args:
        project_root: Root directory of the git repository.

    Returns:
        True if the hook is installed and managed by dbstash.
    """
    raise NotImplementedError
