"""CLI commands for dbstash using typer."""

from __future__ import annotations

from typing import Optional

import typer

app = typer.Typer(
    name="dbstash",
    help="Git-like database snapshots for SQLite.",
    no_args_is_help=True,
)


@app.command()
def init(
    db: Optional[str] = typer.Option(None, help="Path to SQLite database"),
) -> None:
    """Initialize dbstash in the current project."""
    raise NotImplementedError


@app.command()
def save(
    name: str = typer.Argument(..., help="Name for the snapshot"),
    note: Optional[str] = typer.Option(None, help="Description for the stash"),
    encrypt: bool = typer.Option(False, help="Encrypt the snapshot"),
) -> None:
    """Save a snapshot of the current database."""
    raise NotImplementedError


@app.command()
def restore(
    name: str = typer.Argument(..., help="Name of the snapshot to restore"),
) -> None:
    """Restore a database from a snapshot."""
    raise NotImplementedError


@app.command(name="list")
def list_stashes() -> None:
    """List all saved snapshots."""
    raise NotImplementedError


@app.command()
def delete(
    name: str = typer.Argument(..., help="Name of the snapshot to delete"),
) -> None:
    """Delete a snapshot."""
    raise NotImplementedError
