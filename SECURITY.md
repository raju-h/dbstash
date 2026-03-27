# Security Policy

## Reporting a Vulnerability

If you discover a security vulnerability in dbstash, please report it responsibly.

**Do not open a public GitHub issue for security vulnerabilities.**

Instead, please email: **rajuhosseng@gmail.com**

Include:
- Description of the vulnerability
- Steps to reproduce
- Potential impact
- Suggested fix (if any)

You will receive an acknowledgment within 48 hours. Security fixes will be prioritized and released as patch versions.

## Scope

dbstash is a local development tool for SQLite database snapshots. Security concerns include:

- Path traversal in stash names or database paths
- Encryption key handling for encrypted snapshots
- Safe file I/O (atomic writes, temp file cleanup)
- Input validation for CLI arguments

## Supported Versions

| Version | Supported |
|---------|-----------|
| latest  | Yes       |
