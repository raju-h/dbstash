# dbstash

`git stash` for your database.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.9%2B-blue.svg)](https://www.python.org/downloads/)

A universal Python CLI tool for Git-like SQLite database snapshots during local development. Works with Django, Flask, FastAPI, or any project using SQLite.

## Install

```bash
pip install dbstash
```

## Quick Start

```bash
# Initialize dbstash in your project
dbstash init

# Save a snapshot of your current database
dbstash save before-migration

# List all snapshots
dbstash list

# Restore a snapshot
dbstash restore before-migration

# Compare snapshots
dbstash diff before-migration
```

## Features

- **Save & restore** SQLite database snapshots in seconds
- **Diff** schema and data between snapshots
- **Git integration** auto-save/restore database per branch
- **Framework detection** for Django, Flask, and FastAPI
- **Lock** important snapshots to prevent accidental deletion
- **Encrypt** snapshots with AES-256 encryption
- **pytest plugin** for test fixture integration
- **Zero config** works out of the box with sensible defaults

## Documentation

Full documentation: [https://raju-h.github.io/dbstash/](https://raju-h.github.io/dbstash/)

## License

[MIT](LICENSE) - Raju
