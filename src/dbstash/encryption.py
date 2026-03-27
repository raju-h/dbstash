"""Encryption and decryption for dbstash snapshots.

Uses the cryptography library with Fernet (AES-128-CBC + HMAC)
for authenticated encryption of database snapshots.
"""

from __future__ import annotations

from pathlib import Path


def encrypt_file(source: Path, dest: Path, key: bytes) -> None:
    """Encrypt a file using Fernet.

    Args:
        source: Path to the plaintext file.
        dest: Path to write the encrypted file.
        key: Fernet-compatible encryption key.

    Raises:
        EncryptionError: If encryption fails.
    """
    raise NotImplementedError


def decrypt_file(source: Path, dest: Path, key: bytes) -> None:
    """Decrypt a file using Fernet.

    Args:
        source: Path to the encrypted file.
        dest: Path to write the decrypted file.
        key: Fernet-compatible encryption key.

    Raises:
        EncryptionError: If decryption fails.
    """
    raise NotImplementedError


def generate_key() -> bytes:
    """Generate a new Fernet encryption key.

    Returns:
        A new URL-safe base64-encoded 32-byte key.
    """
    raise NotImplementedError
