"""Custom exceptions for dbstash."""


class DbstashException(Exception):
    """Base exception for all dbstash errors."""


class StashNotFoundError(DbstashException):
    """Raised when a requested stash does not exist."""


class StashExistsError(DbstashException):
    """Raised when a stash with the given name already exists."""


class StashLockedError(DbstashException):
    """Raised when attempting to delete a locked stash."""


class DatabaseNotFoundError(DbstashException):
    """Raised when the target database file does not exist."""


class ConfigError(DbstashException):
    """Raised when configuration is invalid or missing."""


class EncryptionError(DbstashException):
    """Raised when encryption or decryption fails."""
